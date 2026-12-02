# gui.impl.lobby.battle_results.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.battle_results.states
- **Objects:** 350
- **Updated:** 2026-12-02 11:10:55

## Objects

### gui.impl.lobby.battle_results.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_results/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 92, 
  "attribute_names": [
    "BigWorld", 
    "BlurredResultTab", 
    "CGF", 
    "CallbackDelayer", 
    "CameraMover", 
    "ClientSelectableCameraObject", 
    "EVENT_BUS_SCOPE", 
    "EventsHandler", 
    "FinancialReportTabProto", 
    "HijackTransition", 
    "IBattleResultsService", 
    "ICustomizationService", 
    "IGuiItemsFactory", 
    "IHangarSpace", 
    "IItemsCache", 
    "LoadingProto", 
    "LoadingWithRetainedCameraProto", 
    "LobbyState", 
    "LobbyStateDescription", 
    "LobbyStateFlags", 
    "Math", 
    "MissionProgressTab", 
    "MissionProgressTabProto", 
    "OverviewState", 
    "OverviewTabProto", 
    "PBSSceneSetup", 
    "PLAYER_TEAM_RESULT", 
    "PostBattleResultsEntryProto", 
    "PostBattleResultsEntryState", 
    "PostBattleResultsProto", 
    "PostBattleResultsState", 
    "PostBattleResultsStateMixin", 
    "PostBattleSystem", 
    "PostBattleTab", 
    "R", 
    "SFViewLobbyState", 
    "SeasonType", 
    "StateFlags", 
    "SubScopeSubLayerState", 
    "SubhangarStateGroupConfig", 
    "SubhangarStateGroupConfigProvider", 
    "SubhangarStateGroups", 
    "SubstateRouter", 
    "SystemMessages", 
    "TeamScoreTabProto", 
    "TrainingRoomState", 
    "TransitionType", 
    "UntrackedState", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "Waiting", 
    "_FinancialReportTab", 
    "_HIDDEN_TANK_LOCATION", 
    "_LoadingState", 
    "_LoadingStateWithRetainedCamera", 
    "_OverviewTab", 
    "_PBS_SUBHANGAR_GROUPS_BY_SIZE", 
    "_SHOULD_GO_BACK_AFTER_LOADING", 
    "_TAB_STATE_ID", 
    "_TANK_SIZE_LOWER_BOUNDS", 
    "_TeamScoreTab", 
    "_getVehicleCDAndOutfit", 
    "_logger", 
    "_moveTank", 
    "backport", 
    "collectBattleResultStatsCtrl", 
    "customizationHangarCFG", 
    "dependency", 
    "events", 
    "first", 
    "g_currentPreviewVehicle", 
    "g_eventBus", 
    "g_pbsFakeData", 
    "generatePostBattleStateClasses", 
    "getArenaImage", 
    "getLobbyStateMachine", 
    "getViewName", 
    "hangarVehicleAABB", 
    "logging", 
    "math", 
    "prbDispatcherProperty", 
    "registerStates", 
    "registerTransitions", 
    "selectItemByTankSize", 
    "shouldHijackPBSEntry", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.BlurredResultTab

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

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.BlurredResultTab._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.BlurredResultTab"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.BlurredResultTab.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.BlurredResultTab"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.CallbackDelayer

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

**Additional Topics:** Battle Logic, Client-Server Communication, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.states.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.states.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.states.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.states.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Damage and Destruction, Events and Handlers

### gui.impl.lobby.battle_results.states.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.states.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.states.CameraMover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "moveCamera", 
    "moveCameraFailed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Camera and View, User Interface

### gui.impl.lobby.battle_results.states.CameraMover.moveCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraManager, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.CameraMover"
}

**Additional Topics:** Battle Logic, Camera and View, User Interface

### gui.impl.lobby.battle_results.states.CameraMover.moveCameraFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.CameraMover"
}

**Additional Topics:** Battle Logic, Camera and View, User Interface

### gui.impl.lobby.battle_results.states.ClientSelectableCameraObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "allCameraObjects", 
    "deselectAll", 
    "hangarSpace", 
    "onDeselect", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onSelect", 
    "setState", 
    "state", 
    "switchCamera"
  ], 
  "bases": [
    "ClientSelectableObject.ClientSelectableObject"
  ]
}

**Additional Topics:** Battle Logic, Camera and View, Client-Server Communication, User Interface

### gui.impl.lobby.battle_results.states.ClientSelectableCameraObject.deselectAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ClientSelectableCameraObject"
}

**Additional Topics:** Battle Logic, Camera and View, Client-Server Communication, User Interface

### gui.impl.lobby.battle_results.states.ClientSelectableCameraObject.onDeselect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ClientSelectableCameraObject"
}

**Additional Topics:** Battle Logic, Camera and View, Client-Server Communication, User Interface

### gui.impl.lobby.battle_results.states.ClientSelectableCameraObject.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ClientSelectableCameraObject"
}

**Additional Topics:** Battle Logic, Camera and View, Client-Server Communication, User Interface

### gui.impl.lobby.battle_results.states.ClientSelectableCameraObject.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ClientSelectableCameraObject"
}

**Additional Topics:** Battle Logic, Camera and View, Client-Server Communication, User Interface

### gui.impl.lobby.battle_results.states.ClientSelectableCameraObject.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ClientSelectableCameraObject"
}

**Additional Topics:** Battle Logic, Camera and View, Client-Server Communication, User Interface

### gui.impl.lobby.battle_results.states.ClientSelectableCameraObject.onSelect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ClientSelectableCameraObject"
}

**Additional Topics:** Battle Logic, Camera and View, Client-Server Communication, User Interface

### gui.impl.lobby.battle_results.states.ClientSelectableCameraObject.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ClientSelectableCameraObject"
}

**Additional Topics:** Battle Logic, Camera and View, Client-Server Communication, User Interface

### gui.impl.lobby.battle_results.states.ClientSelectableCameraObject.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states.ClientSelectableCameraObject"
}

**Additional Topics:** Battle Logic, Camera and View, Client-Server Communication, User Interface

### gui.impl.lobby.battle_results.states.ClientSelectableCameraObject.switchCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ClientSelectableCameraObject"
}

**Additional Topics:** Battle Logic, Camera and View, Client-Server Communication, User Interface

### gui.impl.lobby.battle_results.states.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.states.EventsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.battle_results.states.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.EventsHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.battle_results.states.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.EventsHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.battle_results.states.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.battle_results.states.FinancialReportTabProto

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

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.HijackTransition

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

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.HijackTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.HijackTransition"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.HijackTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.HijackTransition"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IBattleResultsService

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

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.battle_results.states.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface

### gui.impl.lobby.battle_results.states.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.states.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.states.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.states.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Battle Logic, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Damage and Destruction, User Interface

### gui.impl.lobby.battle_results.states.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.impl.lobby.battle_results.states.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Vehicle Customization, User Interface

### gui.impl.lobby.battle_results.states.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.IGuiItemsFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCustomization", 
    "createEquipment", 
    "createGuiItem", 
    "createGuiItemFromCompactDescr", 
    "createGuiItemsOfSameType", 
    "createLootBox", 
    "createModuleMechanicItem", 
    "createOptionalDevice", 
    "createOutfit", 
    "createShell", 
    "createTankman", 
    "createTankmanDossier", 
    "createVehPostProgression", 
    "createVehicle", 
    "createVehicleChassis", 
    "createVehicleDossier", 
    "createVehicleEngine", 
    "createVehicleFuelTank", 
    "createVehicleGun", 
    "createVehicleMechanicItem", 
    "createVehicleRadio", 
    "createVehicleTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IGuiItemsFactory.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IGuiItemsFactory.createAccountDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IGuiItemsFactory.createBadge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IGuiItemsFactory.createCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.IGuiItemsFactory.createEquipment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IGuiItemsFactory.createGuiItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IGuiItemsFactory.createGuiItemFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IGuiItemsFactory.createGuiItemsOfSameType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IGuiItemsFactory.createLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBoxID, lootBoxConfig, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IGuiItemsFactory.createModuleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, itemType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IGuiItemsFactory.createOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IGuiItemsFactory"
}

### gui.impl.lobby.battle_results.states.IGuiItemsFactory.createOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IGuiItemsFactory.createShell

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IGuiItemsFactory"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IGuiItemsFactory.createTankman

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.battle_results.states.IGuiItemsFactory.createTankmanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.battle_results.states.IGuiItemsFactory.createVehPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, state, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.states.IGuiItemsFactory.createVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.battle_results.states.IGuiItemsFactory.createVehicleChassis

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles, Vehicle Physics and Movement

### gui.impl.lobby.battle_results.states.IGuiItemsFactory.createVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.battle_results.states.IGuiItemsFactory.createVehicleEngine

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.battle_results.states.IGuiItemsFactory.createVehicleFuelTank

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IGuiItemsFactory"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IGuiItemsFactory.createVehicleGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.battle_results.states.IGuiItemsFactory.createVehicleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.battle_results.states.IGuiItemsFactory.createVehicleRadio

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.battle_results.states.IGuiItemsFactory.createVehicleTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IGuiItemsFactory"
}

**Additional Topics:** Battle Logic, User Interface, Turrets and Guns, Vehicles

### gui.impl.lobby.battle_results.states.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Battle Logic, Damage and Destruction, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, User Interface

### gui.impl.lobby.battle_results.states.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Vehicle Customization

### gui.impl.lobby.battle_results.states.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.battle_results.states.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.battle_results.states.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.battle_results.states.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.battle_results.states.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.battle_results.states.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Battle Logic, BigWorld Engine, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Battle Logic, File System and Packages, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.battle_results.states.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.battle_results.states.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** User Interface, Battle Logic, Hangar and Garage, Vehicles

### gui.impl.lobby.battle_results.states.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.battle_results.states.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.battle_results.states.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Camera and View, Battle Logic, Entities and Components, User Interface

### gui.impl.lobby.battle_results.states.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states.IHangarSpace"
}

**Additional Topics:** Battle Logic, Detection and Visibility, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.IItemsCache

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

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states.IItemsCache"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.battle_results.states.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IItemsCache"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IItemsCache"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states.IItemsCache"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IItemsCache"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.IItemsCache"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states.IItemsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface

### gui.impl.lobby.battle_results.states.LoadingProto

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

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__goToWhenAABBAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.LoadingProto"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__onSpaceAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.LoadingProto"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__onSpaceOrVehicleChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.LoadingProto"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.battle_results.states.LoadingProto._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.LoadingProto"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.states.LoadingProto._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.LoadingProto"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.LoadingProto._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.LoadingProto"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.LoadingProto.resultsState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states.LoadingProto"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto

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

**Additional Topics:** Battle Logic, Camera and View, User Interface

### gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto"
}

**Additional Topics:** Battle Logic, Camera and View, User Interface

### gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto"
}

**Additional Topics:** Battle Logic, Camera and View, User Interface

### gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto"
}

**Additional Topics:** Battle Logic, Camera and View, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.LobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_LobbyState__onWindowStatusChanged", 
    "_LobbyState__shouldDisposeView", 
    "_LobbyState__subscribeToWindowChanges", 
    "_LobbyState__unsubscribeFromWindowChanges", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onViewExternallyDestroyed", 
    "addGuardTransition", 
    "addNavigationTransition", 
    "compareParams", 
    "getBackNavigationDescription", 
    "getMachine", 
    "getNavigationDescription", 
    "getViewKey", 
    "goBack", 
    "goTo", 
    "makeTransition", 
    "parentOf", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.LobbyState._LobbyState__shouldDisposeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.LobbyState"
}

**Additional Topics:** User Interface, Battle Logic

### gui.impl.lobby.battle_results.states.LobbyState._LobbyState__subscribeToWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.LobbyState"
}

**Additional Topics:** User Interface, Battle Logic, Events and Handlers

### gui.impl.lobby.battle_results.states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.LobbyState"
}

**Additional Topics:** User Interface, Battle Logic, Events and Handlers

### gui.impl.lobby.battle_results.states.LobbyState.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.LobbyState"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.LobbyState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.LobbyState"
}

**Additional Topics:** User Interface, Battle Logic

### gui.impl.lobby.battle_results.states.LobbyState.makeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitionType, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.LobbyState"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.LobbyState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.LobbyState"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.LobbyState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.LobbyState"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.LobbyState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.LobbyState"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.LobbyStateDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "Info"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.LobbyStateDescription"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.LobbyStateFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "HANGAR", 
    "MAX", 
    "POST_BATTLE_RESULTS"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.StateFlags"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.MissionProgressTab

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
    "gui.impl.lobby.battle_results.states.MissionProgressTabProto"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.states.MissionProgressTab._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.MissionProgressTab"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.states.MissionProgressTab.entryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states.MissionProgressTab"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.states.MissionProgressTab.loadingState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states.MissionProgressTab"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.states.MissionProgressTab.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.MissionProgressTab"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.states.MissionProgressTabProto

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

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.states.OverviewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "TAB_NAME", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_SUBHANGAR_GROUPS_BY_TANK_SIZE"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehicleHubChildState"
  ]
}

**Additional Topics:** User Interface, Battle Logic

### gui.impl.lobby.battle_results.states.OverviewState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.OverviewState"
}

**Additional Topics:** User Interface, Battle Logic

### gui.impl.lobby.battle_results.states.OverviewTabProto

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

**Additional Topics:** User Interface, Battle Logic

### gui.impl.lobby.battle_results.states.OverviewTabProto._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.OverviewTabProto"
}

**Additional Topics:** User Interface, Battle Logic

### gui.impl.lobby.battle_results.states.OverviewTabProto.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.OverviewTabProto"
}

**Additional Topics:** User Interface, Battle Logic

### gui.impl.lobby.battle_results.states.PBSSceneSetup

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

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PBSSceneSetup.moveCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraManager, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PBSSceneSetup"
}

**Additional Topics:** Battle Logic, Camera and View, User Interface

### gui.impl.lobby.battle_results.states.PBSSceneSetup.moveCameraFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PBSSceneSetup"
}

**Additional Topics:** Battle Logic, Camera and View, User Interface

### gui.impl.lobby.battle_results.states.PLAYER_TEAM_RESULT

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

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto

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

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.goTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleResultsEntryState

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
    "gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleResultsEntryState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleResultsEntryState"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleResultsEntryState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleResultsEntryState"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleResultsEntryState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleResultsEntryState"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleResultsProto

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

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleResultsProto._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** User Interface, Battle Logic

### gui.impl.lobby.battle_results.states.PostBattleResultsProto._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** User Interface, Battle Logic

### gui.impl.lobby.battle_results.states.PostBattleResultsProto._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleResultsProto._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleResultsProto._preventNavigationOutside

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.states.PostBattleResultsProto.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleResultsProto.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.battle_results.states.PostBattleResultsProto.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** User Interface, Battle Logic

### gui.impl.lobby.battle_results.states.PostBattleResultsProto.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleResultsProto.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleResultsState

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
    "gui.impl.lobby.battle_results.states.PostBattleResultsProto"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleResultsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleResultsState"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleResultsState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleResultsState"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleResultsState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleResultsState"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleResultsStateMixin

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

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "PostBattleActivated", 
    "PostBattleIterate", 
    "Reactions", 
    "applyArenaImage", 
    "onAdded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration

### gui.impl.lobby.battle_results.states.PostBattleSystem.applyArenaImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapImageName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleSystem"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration

### gui.impl.lobby.battle_results.states.PostBattleSystem.onAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dynamicComp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleSystem"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration

### gui.impl.lobby.battle_results.states.PostBattleSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleSystem"
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration

### gui.impl.lobby.battle_results.states.PostBattleTab

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_PostBattleTab__hangarSpace", 
    "_PostBattleTab__onSpaceChanged", 
    "_getEvents", 
    "_onEntered", 
    "_onExited", 
    "entryState", 
    "loadingState", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleTab._PostBattleTab__onSpaceChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleTab"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleTab._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleTab"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.states.PostBattleTab._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleTab"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleTab._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleTab"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleTab.entryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleTab"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleTab.loadingState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleTab"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleTab.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleTab"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.PostBattleTab.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.PostBattleTab"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, User Interface, Resources and Configuration

### gui.impl.lobby.battle_results.states.SFViewLobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getViewLoadCtx", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Battle Logic

### gui.impl.lobby.battle_results.states.SFViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.SFViewLobbyState"
}

**Additional Topics:** User Interface, Battle Logic

### gui.impl.lobby.battle_results.states.SFViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.SFViewLobbyState"
}

**Additional Topics:** User Interface, Battle Logic

### gui.impl.lobby.battle_results.states.SeasonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "COMMON_SEASONS", 
    "DESERT", 
    "EVENT", 
    "RANGE", 
    "REGULAR", 
    "SEASONS", 
    "SUMMER", 
    "UNDEFINED", 
    "WINTER", 
    "fromArenaKind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.SeasonType"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.StateFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEEP_HISTORY", 
    "FINAL", 
    "HISTORY", 
    "HISTORY_TYPE_MASK", 
    "INITIAL", 
    "MAX", 
    "PARALLEL", 
    "SHALLOW_HISTORY", 
    "SINGULAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.SubScopeSubLayerState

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

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.SubScopeSubLayerState"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.SubScopeSubLayerState"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.SubScopeSubLayerState"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.SubScopeSubLayerState"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.SubhangarStateGroupConfig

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

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.battle_results.states.SubhangarStateGroupConfigProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getSubhangarStateGroupConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.battle_results.states.SubhangarStateGroupConfigProvider.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.SubhangarStateGroupConfigProvider"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.battle_results.states.SubhangarStateGroups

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

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.SubhangarStateGroups._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.SubhangarStateGroups"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.battle_results.states.SubstateRouter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "fini", 
    "init", 
    "isObservingState", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.SubstateRouter.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.SubstateRouter"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.SubstateRouter.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.SubstateRouter"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.SubstateRouter.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.SubstateRouter"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.SubstateRouter.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.SubstateRouter"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.TeamScoreTabProto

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

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.TrainingRoomState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "prbEntity"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.battle_results.states.TrainingRoomState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.TrainingRoomState"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.battle_results.states.TrainingRoomState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.TrainingRoomState"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.battle_results.states.TrainingRoomState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.TrainingRoomState"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.battle_results.states.TrainingRoomState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.TrainingRoomState"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.battle_results.states.TrainingRoomState.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states.TrainingRoomState"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.impl.lobby.battle_results.states.TransitionType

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

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.TransitionType._member_type_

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
  "owner_class": "gui.impl.lobby.battle_results.states.TransitionType"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.impl.lobby.battle_results.states.UntrackedState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "LOAD_PARAMS_KEY", 
    "_onEntered", 
    "_onExited", 
    "getParamsExitedWith", 
    "getViewKey", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Vehicle Physics and Movement

### gui.impl.lobby.battle_results.states.UntrackedState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.UntrackedState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicle Physics and Movement

### gui.impl.lobby.battle_results.states.UntrackedState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.UntrackedState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicle Physics and Movement

### gui.impl.lobby.battle_results.states.UntrackedState.getParamsExitedWith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.UntrackedState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicle Physics and Movement

### gui.impl.lobby.battle_results.states.UntrackedState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.UntrackedState"
}

**Additional Topics:** User Interface, Battle Logic, Vehicle Physics and Movement

### gui.impl.lobby.battle_results.states.UntrackedState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.UntrackedState"
}

**Additional Topics:** Battle Logic, User Interface, Vehicle Physics and Movement

### gui.impl.lobby.battle_results.states.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** User Interface, Battle Logic

### gui.impl.lobby.battle_results.states.ViewKey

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

**Additional Topics:** User Interface, Battle Logic

### gui.impl.lobby.battle_results.states.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.Waiting"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.Waiting"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.states.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.Waiting"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.Waiting"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.Waiting"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.Waiting"
}

**Additional Topics:** User Interface, Battle Logic

### gui.impl.lobby.battle_results.states.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.Waiting"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.Waiting"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.Waiting"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.Waiting"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.Waiting"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.Waiting"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.Waiting"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.Waiting"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.Waiting"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states.Waiting"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states._FinancialReportTab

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
    "gui.impl.lobby.battle_results.states.FinancialReportTabProto"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states._FinancialReportTab._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states._FinancialReportTab"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states._FinancialReportTab.entryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states._FinancialReportTab"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states._FinancialReportTab.loadingState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states._FinancialReportTab"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states._LoadingState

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
    "gui.impl.lobby.battle_results.states.LoadingProto"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states._LoadingState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states._LoadingState"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states._LoadingState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states._LoadingState"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states._LoadingState.resultsState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states._LoadingState"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states._LoadingStateWithRetainedCamera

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
    "gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto"
  ]
}

**Additional Topics:** Battle Logic, Camera and View, User Interface

### gui.impl.lobby.battle_results.states._LoadingStateWithRetainedCamera._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states._LoadingStateWithRetainedCamera"
}

**Additional Topics:** Battle Logic, Camera and View, User Interface

### gui.impl.lobby.battle_results.states._LoadingStateWithRetainedCamera.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states._LoadingStateWithRetainedCamera"
}

**Additional Topics:** Battle Logic, Camera and View, User Interface

### gui.impl.lobby.battle_results.states._LoadingStateWithRetainedCamera.resultsState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states._LoadingStateWithRetainedCamera"
}

**Additional Topics:** Battle Logic, Camera and View, User Interface

### gui.impl.lobby.battle_results.states._OverviewTab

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
    "gui.impl.lobby.battle_results.states.OverviewTabProto"
  ]
}

**Additional Topics:** User Interface, Battle Logic

### gui.impl.lobby.battle_results.states._OverviewTab._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states._OverviewTab"
}

**Additional Topics:** User Interface, Battle Logic

### gui.impl.lobby.battle_results.states._OverviewTab.entryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states._OverviewTab"
}

**Additional Topics:** User Interface, Battle Logic

### gui.impl.lobby.battle_results.states._OverviewTab.loadingState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states._OverviewTab"
}

**Additional Topics:** User Interface, Battle Logic

### gui.impl.lobby.battle_results.states._SHOULD_GO_BACK_AFTER_LOADING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shouldGoBackAfterLoading

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states._TAB_STATE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tabStateId

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states._TeamScoreTab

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
    "gui.impl.lobby.battle_results.states.TeamScoreTabProto"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states._TeamScoreTab._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states._TeamScoreTab"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states._TeamScoreTab.entryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states._TeamScoreTab"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states._TeamScoreTab.loadingState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.states._TeamScoreTab"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states._TeamScoreTab.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.states._TeamScoreTab"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states._getVehicleCDAndOutfit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battleResultsService, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.battle_results.states._logger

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

**Additional Topics:** Battle Logic, User Interface, Logging and Diagnostics

### gui.impl.lobby.battle_results.states._moveTank

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (hangarConfig, position, yawPitchRoll)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.battle_results.states.collectBattleResultStatsCtrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.customizationHangarCFG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage, Battle Logic, Vehicle Customization, User Interface

### gui.impl.lobby.battle_results.states.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.g_currentPreviewVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** User Interface, Battle Logic, Vehicles

### gui.impl.lobby.battle_results.states.g_pbsFakeData

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "vehCameraSmallOffset", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehCameraMediumOffset", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleName", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "vehicleAndOffsets", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "gui.battle_results.service._PostBattleFakeData"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.generatePostBattleStateClasses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.getArenaImage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.getViewName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewAlias, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic

### gui.impl.lobby.battle_results.states.hangarVehicleAABB

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage, Battle Logic, User Interface, Vehicles

### gui.impl.lobby.battle_results.states.prbDispatcherProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (lsm)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (lsm)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.battle_results.states.selectItemByTankSize

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.battle_results.states.shouldHijackPBSEntry

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

## Relationships

- gui.impl.lobby.battle_results.states - **IMPORTS** -> CGF (Runtime module namespace reference)
- gui.impl.lobby.battle_results.states._TeamScoreTab - **INHERITS** -> gui.impl.lobby.battle_results.states.TeamScoreTabProto (Runtime class __bases__)
- gui.impl.lobby.battle_results.states._TeamScoreTab - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states._TeamScoreTab.loadingState (Runtime property descriptor)
- gui.impl.lobby.battle_results.states._TeamScoreTab - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states._TeamScoreTab.entryState (Runtime property descriptor)
- gui.impl.lobby.battle_results.states._TeamScoreTab - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states._TeamScoreTab.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.battle_results.states._TeamScoreTab - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states._TeamScoreTab._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.prbDispatcherProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.PostBattleResultsState - **INHERITS** -> gui.impl.lobby.battle_results.states.PostBattleResultsProto (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.PostBattleResultsState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleResultsState.registerStates (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleResultsState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleResultsState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleResultsState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleResultsState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PBSSceneSetup - **INHERITS** -> gui.subhangar.subhangar_state_groups.CameraMover (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.PBSSceneSetup - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PBSSceneSetup.moveCamera (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PBSSceneSetup - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PBSSceneSetup.moveCameraFailed (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LobbyStateFlags - **INHERITS** -> frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- gui.impl.lobby.battle_results.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.battle_results.states._LoadingStateWithRetainedCamera - **INHERITS** -> gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto (Runtime class __bases__)
- gui.impl.lobby.battle_results.states._LoadingStateWithRetainedCamera - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states._LoadingStateWithRetainedCamera._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.battle_results.states._LoadingStateWithRetainedCamera - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states._LoadingStateWithRetainedCamera.resultsState (Runtime property descriptor)
- gui.impl.lobby.battle_results.states._LoadingStateWithRetainedCamera - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states._LoadingStateWithRetainedCamera.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.MissionProgressTabProto - **INHERITS** -> gui.impl.lobby.battle_results.states.BlurredResultTab (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto - **INHERITS** -> gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.getSubhangarStateGroupConfig (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.serializeParams (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto._onExited (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto._onEntered (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.goTo (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.SFViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.SFViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.SFViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.SFViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.SFViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.impl.lobby.battle_results.states - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.service._PostBattleFakeData (Instance found in module global namespace)
- gui.impl.lobby.battle_results.states - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.impl.lobby.battle_results.states.IGuiItemsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IGuiItemsFactory - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.FinancialReportTabProto - **INHERITS** -> gui.impl.lobby.battle_results.states.BlurredResultTab (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.SeasonType - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ClientSelectableCameraObject - **INHERITS** -> ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ClientSelectableCameraObject - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states.ClientSelectableCameraObject.state (Runtime property descriptor)
- gui.impl.lobby.battle_results.states.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ClientSelectableCameraObject.setState (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.TransitionType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.TransitionType - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.TransitionType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleTab - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.PostBattleTab - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.PostBattleTab - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states.PostBattleTab.loadingState (Runtime property descriptor)
- gui.impl.lobby.battle_results.states.PostBattleTab - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleTab.serializeParams (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleTab - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleTab.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleTab - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleTab._PostBattleTab__onSpaceChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleTab - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleTab._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleTab - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states.PostBattleTab.entryState (Runtime property descriptor)
- gui.impl.lobby.battle_results.states.PostBattleTab - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleTab._onExited (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleTab - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleTab._onEntered (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleResultsProto - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.PostBattleResultsProto - **INHERITS** -> gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.PostBattleResultsProto - **INHERITS** -> gui.battle_results.service.PostBattleResultsStateMixin (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleResultsProto.serializeParams (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleResultsProto.getSubhangarStateGroupConfig (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleResultsProto._getView (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleResultsProto.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleResultsProto._preventNavigationOutside (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleResultsProto._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleResultsProto.getViewKey (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states.PostBattleResultsProto.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleResultsProto._onExited (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleResultsProto - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleResultsProto._onEntered (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LoadingProto - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.LoadingProto - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.LoadingProto - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__goToWhenAABBAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LoadingProto - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__onSpaceOrVehicleChange (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LoadingProto - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LoadingProto._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LoadingProto - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LoadingProto._onExited (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LoadingProto - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__onSpaceAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LoadingProto - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states.LoadingProto.resultsState (Runtime property descriptor)
- gui.impl.lobby.battle_results.states.LoadingProto - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LoadingProto._onEntered (Runtime class dictionary)
- gui.impl.lobby.battle_results.states - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.battle_results.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states.IHangarSpace.space (Runtime property descriptor)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IHangarSpace.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IHangarSpace.destroy (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states.IHangarSpace.isPremium (Runtime property descriptor)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states.IHangarSpace.spaceID (Runtime property descriptor)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states.IHangarSpace.spacePath (Runtime property descriptor)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states.IHangarSpace.inited (Runtime property descriptor)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.impl.lobby.battle_results.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.states - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.battle_results.states._OverviewTab - **INHERITS** -> gui.impl.lobby.battle_results.states.OverviewTabProto (Runtime class __bases__)
- gui.impl.lobby.battle_results.states._OverviewTab - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states._OverviewTab.loadingState (Runtime property descriptor)
- gui.impl.lobby.battle_results.states._OverviewTab - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states._OverviewTab.entryState (Runtime property descriptor)
- gui.impl.lobby.battle_results.states._OverviewTab - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states._OverviewTab._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.SubhangarStateGroupConfigProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.SubhangarStateGroupConfigProvider - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.SubhangarStateGroupConfigProvider.getSubhangarStateGroupConfig (Runtime class dictionary)
- gui.impl.lobby.battle_results.states - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.battle_results.states - **IMPORTS** -> math (Runtime module namespace reference)
- gui.impl.lobby.battle_results.states.HijackTransition - **INHERITS** -> gui.lobby_state_machine.transitions.GuardTransition (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.HijackTransition - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.HijackTransition.execute (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.HijackTransition - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.HijackTransition.getPriority (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.SubstateRouter - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.SubstateRouter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.SubstateRouter.fini (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.SubstateRouter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.SubstateRouter.onEnterState (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.SubstateRouter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.SubstateRouter.isObservingState (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.SubstateRouter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.SubstateRouter.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.buyItems (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.fini (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.createCtx (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.getStyles (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.getPaints (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.getItems (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.getCtx (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.ICustomizationService.sellItem (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IBattleResultsService.fini (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IBattleResultsService.clear (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IBattleResultsService.postResult (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IBattleResultsService.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.impl.lobby.battle_results.states - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.impl.lobby.battle_results.states.PLAYER_TEAM_RESULT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.SubhangarStateGroupConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.EventsHandler._getListeners (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.EventsHandler._subscribe (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.EventsHandler._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.CallbackDelayer.destroy (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.OverviewState - **INHERITS** -> gui.impl.lobby.vehicle_hub.states._VehicleHubChildState (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.OverviewState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.OverviewState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.TrainingRoomState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.TrainingRoomState - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states.TrainingRoomState.prbEntity (Runtime property descriptor)
- gui.impl.lobby.battle_results.states.TrainingRoomState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.TrainingRoomState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.TrainingRoomState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.TrainingRoomState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.TrainingRoomState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.TrainingRoomState._onExited (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.TrainingRoomState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.TrainingRoomState._onEntered (Runtime class dictionary)
- gui.impl.lobby.battle_results.states - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.impl.lobby.battle_results.states - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.impl.lobby.battle_results.states.MissionProgressTab - **INHERITS** -> gui.impl.lobby.battle_results.states.MissionProgressTabProto (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.MissionProgressTab - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states.MissionProgressTab.loadingState (Runtime property descriptor)
- gui.impl.lobby.battle_results.states.MissionProgressTab - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states.MissionProgressTab.entryState (Runtime property descriptor)
- gui.impl.lobby.battle_results.states.MissionProgressTab - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.MissionProgressTab.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.MissionProgressTab - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.MissionProgressTab._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.battle_results.states._FinancialReportTab - **INHERITS** -> gui.impl.lobby.battle_results.states.FinancialReportTabProto (Runtime class __bases__)
- gui.impl.lobby.battle_results.states._FinancialReportTab - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states._FinancialReportTab.loadingState (Runtime property descriptor)
- gui.impl.lobby.battle_results.states._FinancialReportTab - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states._FinancialReportTab.entryState (Runtime property descriptor)
- gui.impl.lobby.battle_results.states._FinancialReportTab - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states._FinancialReportTab._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.battle_results.states._LoadingState - **INHERITS** -> gui.impl.lobby.battle_results.states.LoadingProto (Runtime class __bases__)
- gui.impl.lobby.battle_results.states._LoadingState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states._LoadingState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.battle_results.states._LoadingState - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states._LoadingState.resultsState (Runtime property descriptor)
- gui.impl.lobby.battle_results.states._LoadingState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states._LoadingState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.OverviewTabProto - **INHERITS** -> gui.impl.lobby.battle_results.states.PostBattleTab (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.OverviewTabProto - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.OverviewTabProto.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.OverviewTabProto - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.OverviewTabProto._onEntered (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.UntrackedState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.UntrackedState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.UntrackedState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.UntrackedState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.UntrackedState.getViewKey (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.UntrackedState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.UntrackedState._onExited (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.UntrackedState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.UntrackedState.getParamsExitedWith (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.UntrackedState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.UntrackedState._onEntered (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleResultsStateMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.states - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.battle_results.states.SubhangarStateGroups - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.SubhangarStateGroups - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.SubhangarStateGroups._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.PostBattleSystem - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleSystem.update (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleSystem - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleSystem.onAdded (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleSystem - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleSystem.applyArenaImage (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleResultsEntryState - **INHERITS** -> gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.PostBattleResultsEntryState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleResultsEntryState.registerStates (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleResultsEntryState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleResultsEntryState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.PostBattleResultsEntryState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.PostBattleResultsEntryState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.CameraMover - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.CameraMover - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.CameraMover.moveCamera (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.CameraMover - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.CameraMover.moveCameraFailed (Runtime class dictionary)
- gui.impl.lobby.battle_results.states - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto - **INHERITS** -> gui.impl.lobby.battle_results.states.LoadingProto (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto - **INHERITS** -> gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto.getSubhangarStateGroupConfig (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto._onExited (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto._onEntered (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.BlurredResultTab - **INHERITS** -> gui.impl.lobby.battle_results.states.PostBattleTab (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.BlurredResultTab - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.BlurredResultTab.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.BlurredResultTab - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.BlurredResultTab._onEntered (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_results.states.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.battle_results.states.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.states.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.battle_results.states.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.TeamScoreTabProto - **INHERITS** -> gui.impl.lobby.battle_results.states.BlurredResultTab (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.LobbyStateDescription - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LobbyStateDescription.Info (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LobbyState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.impl.lobby.battle_results.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LobbyState.getMachine (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LobbyState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LobbyState.makeTransition (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LobbyState.getViewKey (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LobbyState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LobbyState.registerStates (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LobbyState.compareParams (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LobbyState.goTo (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LobbyState.goBack (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LobbyState.parentOf (Runtime class dictionary)
- gui.impl.lobby.battle_results.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.states.LobbyState._onEntered (Runtime class dictionary)