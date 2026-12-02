# gui.Scaleform.daapi.view.lobby.hangar.hangar_header

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.hangar.hangar_header
- **Objects:** 350
- **Updated:** 2026-12-02 11:01:29

## Objects

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/hangar/hangar_header.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "ActiveWidgets", 
    "BigWorld", 
    "HANGAR_ALIASES", 
    "HangarHeader", 
    "HangarHeaderMeta", 
    "IBattleMattersController", 
    "IBattleRoyaleController", 
    "IEventBoardController", 
    "IEventBoardsListener", 
    "IEventsCache", 
    "IGlobalListener", 
    "IHangarGuiController", 
    "ILimitedUIController", 
    "ILiveOpsWebEventsController", 
    "ILobbyContext", 
    "IMapboxController", 
    "IMarathonEventsController", 
    "IRankedBattlesController", 
    "LUI_RULES", 
    "QuestFlagTypes", 
    "_SCREEN_WIDTH_FOR_MARATHON_GROUP", 
    "_logger", 
    "absolute_import", 
    "constants", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_currentVehicle", 
    "g_guiResetters", 
    "getSupportedArenaBonusTypeFor", 
    "logging", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ActiveWidgets

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CENTER", 
    "LEFT", 
    "RIGHT", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ActiveWidgets.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ActiveWidgets"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HANGAR_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 56, 
  "attribute_names": [
    "ALERT_MESSAGE_BLOCK", 
    "AMMUNITION_PANEL", 
    "AMMUNITION_PANEL_INJECT", 
    "AMMUNITION_SETUP_VIEW_INJECT", 
    "AMMUNITION_SETUP_VIEW_VEHICLE_PARAMS", 
    "BATTLEPASS_TANK_CAROUSEL", 
    "BATTLE_MATTERS_ENTRY_POINT", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CAROUSEL_EVENT_ENTRY_HOLDER", 
    "CHALLENGES_EVENT_BANNER", 
    "CREW_PANEL_INJECT", 
    "EPICBATTLE_TANK_CAROUSEL", 
    "EPIC_PRIME_TIME", 
    "EPIC_WIDGET", 
    "EVENT_BAN_INFO_COMPONENT", 
    "EVENT_COINS_COMPONENT", 
    "EVENT_CREW_BOOSTER_COMPONENT", 
    "EVENT_CREW_HEALING_COMPONENT", 
    "EVENT_QUESTS_COMPONENT", 
    "EVENT_TANK_RENT_COMPONENT", 
    "HE20_EVENT_ENTRY_POINT", 
    "HEADER", 
    "LIVE_OPS_WEB_EVENTS_ENTRY_POINT", 
    "MAPBOX_TANK_CAROUSEL", 
    "PERSONAL_RESERVES_WIDGET_INJECT", 
    "PLAYER_SATISFACTION_WIDGET", 
    "POST_PROGRESSION_CMP_INJECT", 
    "POST_PROGRESSION_INJECT", 
    "POST_PROGRESSION_VEHICLE_PARAMS", 
    "POST_PROGRESSION_VIEW", 
    "PRESTIGE_PROGRESS_WIDGET", 
    "PROGRESSIVE_REWARD_WIDGET", 
    "RANKED_PRIME_TIME", 
    "RANKED_TANK_CAROUSEL", 
    "RANKED_WIDGET", 
    "RESEARCH_PANEL", 
    "RESOURCE_WELL_EVENT_BANNER", 
    "SENIORITY_AWARDS_EVENT_BANNER", 
    "STRONGHOLD_EVENT_BANNER", 
    "TANK_CAROUSEL", 
    "TANK_CAROUSEL_UI", 
    "VEHICLE_PARAMETERS", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_MIXED", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NEGATIVE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NONE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_POSITIVE", 
    "VEH_PARAM_RENDERER_STATE_ADVANCED", 
    "VEH_PARAM_RENDERER_STATE_EXTRA", 
    "VEH_PARAM_RENDERER_STATE_LINE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_BOTTOM", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_HangarHeader__battleMattersController", 
    "_HangarHeader__battleRoyaleController", 
    "_HangarHeader__getCurentArenaBonusType", 
    "_HangarHeader__hangarGuiCtrl", 
    "_HangarHeader__limitedUIController", 
    "_HangarHeader__liveOpsWebEventsController", 
    "_HangarHeader__lobbyContext", 
    "_HangarHeader__mapboxCtrl", 
    "_HangarHeader__onBattleMattersStateChanged", 
    "_HangarHeader__onChangeScreenResolution", 
    "_HangarHeader__onServerSettingChanged", 
    "_HangarHeader__rankedController", 
    "_HangarHeader__screenWidth", 
    "_HangarHeader__updateBattleMattersEntryPoint", 
    "_HangarHeader__updateRightWidget", 
    "_HangarHeader__updateVOHeader", 
    "_HangarHeader__updateWidget", 
    "_currentVehicle", 
    "_dispose", 
    "_eventsCache", 
    "_eventsController", 
    "_makeHeaderVO", 
    "_marathonsCtrl", 
    "_populate", 
    "onPrbEntitySwitched", 
    "onQuestBtnClick", 
    "onUpdateHangarFlag", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.HangarHeaderMeta.HangarHeaderMeta", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "gui.event_boards.listener.IEventBoardsListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__getCurentArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__onBattleMattersStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__onChangeScreenResolution

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__updateBattleMattersEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__updateRightWidget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__updateVOHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__updateWidget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._makeHeaderVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader.onQuestBtnClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questType, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader.onUpdateHangarFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "as_addEntryPointS", 
    "as_addSecondaryEntryPointS", 
    "as_setDataS", 
    "onQuestBtnClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta.as_addEntryPointS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta.as_addSecondaryEntryPointS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias, isRight)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta.onQuestBtnClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questType, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController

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

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getCompensationBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getCountBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getCurrentQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getDelayedRewardCurrencyToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

**Additional Topics:** Progression and Economy

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getDelayedRewardToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getIntermediateQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getNotCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getQuestByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getQuestsWithDelayedReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getRegularBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.hasAccessToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.hasDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.hasDelayedRewardsInQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.hasLinkedIntermediateQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isCompensationBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isCompensationBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isIntermediateBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isIntermediateBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isRegularBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isRegularBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.progressWatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.showAwardView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "cleanEventsData", 
    "getEvents", 
    "getEventsSettingsData", 
    "getHangarFlag", 
    "getHangarFlagData", 
    "getLeaderboard", 
    "getMyEventsTopData", 
    "getMyLeaderboardInfo", 
    "getPlayerEventsData", 
    "getPlayerProgression", 
    "hasEvents", 
    "isElenQuestsStatusWrong", 
    "joinEvent", 
    "leaveEvent", 
    "updateHangarFlag"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.cleanEventsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getEventsSettingsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getHangarFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getHangarFlagData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getLeaderboard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getMyEventsTopData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getMyLeaderboardInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getPlayerEventsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getPlayerProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.hasEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.isElenQuestsStatusWrong

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.joinEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.leaveEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.updateHangarFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardsListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onUpdateHangarFlag"
  ], 
  "bases": [
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardsListener.onUpdateHangarFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache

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

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener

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

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController.IHangarGuiDynamicEconomics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController.IHangarGuiProvidersHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController.IHangarGuiScaleformController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController.IHangarGuiSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController.currentGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController.dynamicEconomics

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController.sfController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.completeAllRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.completeAllRulesByTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleTypes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.completeRule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.configVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.isInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.isRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.isUserSettingsMayShow

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.startObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.startObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.stopObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.stopObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.version

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "canShowEventsTab", 
    "canShowHangarEntryPoint", 
    "eventConfig", 
    "eventEnd", 
    "eventStart", 
    "eventState", 
    "eventUniqueName", 
    "eventUrl", 
    "getEventTabVisited", 
    "getIsFirstEventEntry", 
    "isEnabled", 
    "isEntryPointSmall", 
    "isHighQualityPreset", 
    "markEventEntered", 
    "markEventTabVisited", 
    "onEventStateChanged", 
    "onSettingsChanged", 
    "postEventEnd", 
    "preEventStart", 
    "previousEventState"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.canShowEventsTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.canShowHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.eventConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.eventEnd

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.eventStart

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.eventState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.eventUniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.eventUrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.getEventTabVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.getIsFirstEventEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.isEntryPointSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.isHighQualityPreset

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.markEventEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.markEventTabVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.postEventEnd

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.preEventStart

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.previousEventState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.addProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.addVisitedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.forceUpdateProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.getPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.getProgressionRestartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.getUnseenItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.handleSurveyCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, surveyData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.isMapVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.isMapboxMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.isMapboxPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.removeProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.selectMapboxBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.setPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, numBattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.showMapboxInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.showSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.surveyManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "addMarathon", 
    "delMarathon", 
    "doesShowAnyMissionsTab", 
    "getFirstEnabledMarathon", 
    "getMarathon", 
    "getMarathons", 
    "getPrefix", 
    "getPrimaryMarathon", 
    "getQuestsData", 
    "getTokensData", 
    "getVisibleInPostBattleQuests", 
    "isAnyActive", 
    "onFlagUpdateNotify", 
    "onMarathonDataChanged", 
    "onVehicleReceived"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.addMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.delMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.doesShowAnyMissionsTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getFirstEnabledMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getMarathons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getPrimaryMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getQuestsData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getTokensData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getVisibleInPostBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.isAnyActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 82, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.awardWindowShouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankChangeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.clearRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.clearWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.doActionOnEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getAwardTypeByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getBonusBattlesMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientBonusBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientEfficiencyDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientShields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getCompletedYearQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getCurrentDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getCurrentPointToCrystalRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getEntitlementEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getExpectedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getLeagueRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getMaxPossibleRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getQualificationQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getQuestsForRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRankChangeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRankDisplayInfoForBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRanksChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftRequiredBorder, rightRequiredBorder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRanksChainExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRanksChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRanksTops

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getStatsComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getSuitableVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getTotalQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getWebSeasonProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getYearAwardsPointsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getYearLBSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getYearLBState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getYearRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getYearRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getYearRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.hasPrimeTimesTotalLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.hasSpecialSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.hasVehicleRankedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isAccountMastered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isRankedPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isRankedShopEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isSeasonRewarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isUnset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isYearGap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isYearLBEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isYearRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.runQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.setRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.showRankedAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankedInfo, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.showRankedBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.suitableVehicleIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.updateClientValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.QuestFlagTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE", 
    "BATTLE_ROYALE", 
    "ELEN", 
    "EPIC", 
    "MAPBOX", 
    "MARATHON", 
    "PERSONAL_MISSIONS", 
    "RANKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header._SCREEN_WIDTH_FOR_MARATHON_GROUP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1300

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header._logger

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

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.g_currentVehicle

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

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.getSupportedArenaBonusTypeFor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, isInUnit)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.showSurvey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.surveyManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta.onQuestBtnClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta.as_addEntryPointS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta.as_addSecondaryEntryPointS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardsListener - **INHERITS** -> gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardsListener.onUpdateHangarFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader - **INHERITS** -> gui.Scaleform.daapi.view.meta.HangarHeaderMeta.HangarHeaderMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader - **INHERITS** -> gui.event_boards.listener.IEventBoardsListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__onChangeScreenResolution (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__updateRightWidget (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__updateWidget (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__getCurentArenaBonusType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._makeHeaderVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader.onUpdateHangarFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader.onQuestBtnClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__updateVOHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__onBattleMattersStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__updateBattleMattersEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getMarathons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.addMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getTokensData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.isAnyActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getFirstEnabledMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.doesShowAnyMissionsTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.delMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getPrefix (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getPrimaryMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getVisibleInPostBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getQuestsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.QuestFlagTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.cleanEventsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.hasEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getMyLeaderboardInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.joinEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getPlayerEventsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getMyEventsTopData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getLeaderboard (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.updateHangarFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.leaveEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getHangarFlagData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getEventsSettingsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getPlayerProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getHangarFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.isElenQuestsStatusWrong (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController.IHangarGuiDynamicEconomics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController.IHangarGuiSubSystem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController.IHangarGuiProvidersHolder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController.sfController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController.IHangarGuiScaleformController (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.prefetcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.questsProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getRentAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getItemAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HANGAR_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ActiveWidgets - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ActiveWidgets - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ActiveWidgets.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.isInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.version (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.eventStart (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.isHighQualityPreset (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.eventUrl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.canShowHangarEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.previousEventState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.eventUniqueName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.getIsFirstEventEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.markEventTabVisited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.getEventTabVisited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.eventConfig (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.canShowEventsTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.postEventEnd (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.eventState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.preEventStart (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.eventEnd (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.markEventEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.isEntryPointSmall (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.fightClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getModeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)