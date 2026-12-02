# gui.impl.lobby.personal_missions_30.state

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.personal_missions_30.state
- **Objects:** 350
- **Updated:** 2026-12-02 11:12:54

## Objects

### gui.impl.lobby.personal_missions_30.state

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/personal_missions_30/state.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 70, 
  "attribute_names": [
    "AnimationState", 
    "AssemblingManager", 
    "AssemblingState", 
    "CampaignSelectorState", 
    "EVENT_BUS_SCOPE", 
    "EventsHandler", 
    "HangarState", 
    "HijackTransition", 
    "IAppLoader", 
    "IEventsCache", 
    "IGuiLoader", 
    "IHangarSpace", 
    "IntroKeys", 
    "LobbyState", 
    "LobbyStateDescription", 
    "MainScreenState", 
    "MissionCategory", 
    "MissionsState", 
    "NavigationTransition", 
    "OperationState", 
    "OverviewState", 
    "PERSONAL_MISSIONS_SUB_HANGAR_IS_READY", 
    "PM_BRANCH", 
    "PersonalMissions3EntryState", 
    "PersonalMissions3State", 
    "ProgressionState", 
    "R", 
    "SoundGroups", 
    "SoundsKeys", 
    "StateFlags", 
    "StylePreviewState", 
    "SubScopeSubLayerState", 
    "SubhangarStateGroupConfig", 
    "SubhangarStateGroupConfigProvider", 
    "SubhangarStateGroups", 
    "TransitionType", 
    "UserMissionsState", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "ViewLobbyState", 
    "ViewStatus", 
    "_LoadingState", 
    "_OPAQUE_BACKGROUND_ALPHA", 
    "_PersonalMissionsChildState", 
    "_SpecialPM3Transition", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "canOpenOperationPage", 
    "dependency", 
    "getBranchByOperationId", 
    "getBranchSortedPmOperations", 
    "getCurrentOperationLastInstalledDetail", 
    "getOperationStatus", 
    "isIntroShown", 
    "logging", 
    "openInfoPageScreen", 
    "partial", 
    "registerStates", 
    "registerTransitions", 
    "showHangar", 
    "showPM30IntroWindow", 
    "showWithoutAwardListOperationIntroWindow", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AnimationState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ANIMATION_STARTED", 
    "ASSEMBLING", 
    "CONTINUE_BACK", 
    "CONTINUE_CLAIM_DETAIL", 
    "CONTINUE_DETAIL_INFO", 
    "IDLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Animation, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AnimationState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AnimationState"
}

**Additional Topics:** Animation, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "_AssemblingManager__activateAddition", 
    "_AssemblingManager__activateStage", 
    "_AssemblingManager__activateStageFade", 
    "_AssemblingManager__activateStages", 
    "_AssemblingManager__activateVehicleGO", 
    "_AssemblingManager__deactivateAddition", 
    "_AssemblingManager__deactivateStage", 
    "_AssemblingManager__deactivateStageFade", 
    "_AssemblingManager__getStage", 
    "_AssemblingManager__getStageAddition", 
    "_AssemblingManager__getVehicleGOForOperation", 
    "_AssemblingManager__notifyCursorOver3DScene", 
    "_AssemblingManager__onAnimationFinished", 
    "_AssemblingManager__onCameraSwitched", 
    "_AssemblingManager__onMouseOver3dScene", 
    "_AssemblingManager__onMoveSpace", 
    "_AssemblingManager__onVideoFinished", 
    "_AssemblingManager__setAndActivateVehicleGO", 
    "_AssemblingManager__switchByCameraName", 
    "activateSelectableLogic", 
    "assembleObtainedStages", 
    "assembleStage", 
    "changeVehicleGO", 
    "deactivate", 
    "deactivateSelectableLogic", 
    "deactivateVehicleGO", 
    "destroy", 
    "getCameraEvents", 
    "getCameraManager", 
    "getHangarOperationsManager", 
    "hangarSpace", 
    "init", 
    "inited", 
    "isRewardAssemblingInProgress", 
    "isSwitchingToFreeFarCameraNeeded", 
    "isSwitchingToTopCameraNeeded", 
    "isVehicleGOForOperationReady", 
    "onFocus", 
    "setHangarProgressionStateOff", 
    "setHangarProgressionStateOn", 
    "setRewardAssemblingInProgress", 
    "startTopCameraAnimation", 
    "switchCameraToFreeFarPosition", 
    "switchCameraToFreePosition", 
    "switchCameraToMainPosition", 
    "switchCameraToStagePosition", 
    "switchCameraToTopPosition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__activateAddition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, additionKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__activateStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stageNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__activateStageFade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stageFade)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__activateStages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stageNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__deactivateAddition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, additionKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__deactivateStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stageNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__deactivateStageFade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__getStage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__getStageAddition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, additionKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__getVehicleGOForOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** Missions and Objectives, User Interface, Vehicles

### gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__notifyCursorOver3DScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__onAnimationFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** Animation, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__onCameraSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** Camera and View, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__onMouseOver3dScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** User Interface, Controls and Input, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__onMoveSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (args=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__onVideoFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__setAndActivateVehicleGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleGOForOperation, vehicleStagesComponent, operationID, currentStage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__switchByCameraName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** Camera and View, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager.activateSelectableLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager.assembleObtainedStages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager.assembleStage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager.changeVehicleGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationID, currentStage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.state.AssemblingManager.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager.deactivateSelectableLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager.deactivateVehicleGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.state.AssemblingManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** Damage and Destruction, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager.getCameraEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** Camera and View, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager.getCameraManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** Camera and View, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager.getHangarOperationsManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage

### gui.impl.lobby.personal_missions_30.state.AssemblingManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager.isRewardAssemblingInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.state.AssemblingManager.isSwitchingToTopCameraNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** Camera and View, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager.isVehicleGOForOperationReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** Missions and Objectives, User Interface, Vehicles

### gui.impl.lobby.personal_missions_30.state.AssemblingManager.onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager.setHangarProgressionStateOff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.state.AssemblingManager.setRewardAssemblingInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.state.AssemblingManager.startTopCameraAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** Animation, Camera and View, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager.switchCameraToFreeFarPosition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** Camera and View, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager.switchCameraToFreePosition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** Camera and View, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager.switchCameraToMainPosition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** Camera and View, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager.switchCameraToStagePosition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** Camera and View, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingManager.switchCameraToTopPosition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingManager"
}

**Additional Topics:** Camera and View, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getNavigationDescriptionTitle", 
    "_onEntered", 
    "_onExited", 
    "getBackNavigationDescription", 
    "goTo"
  ], 
  "bases": [
    "gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingState._getNavigationDescriptionTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.AssemblingState.goTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.AssemblingState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.CampaignSelectorState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getBackNavigationDescription", 
    "getNavigationDescription", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state.CampaignSelectorState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.CampaignSelectorState"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state.CampaignSelectorState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.CampaignSelectorState"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state.CampaignSelectorState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.CampaignSelectorState"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state.CampaignSelectorState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.CampaignSelectorState"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state.EVENT_BUS_SCOPE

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

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.EventsHandler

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

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.personal_missions_30.state.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.EventsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.personal_missions_30.state.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.EventsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.personal_missions_30.state.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.personal_missions_30.state.HangarState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.HangarState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.HangarState"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.HangarState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.HangarState"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.HangarState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.HangarState"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.HijackTransition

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

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.HijackTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.HijackTransition"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.HijackTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.HijackTransition"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, User Interface

### gui.impl.lobby.personal_missions_30.state.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.impl.lobby.personal_missions_30.state.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache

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

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.state.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Store and Purchases

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.state.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.state.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.personal_missions_30.state.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.state.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.personal_missions_30.state.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Logging and Diagnostics, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Missions and Objectives, Platform and System Integration

### gui.impl.lobby.personal_missions_30.state.IHangarSpace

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

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface, Hangar and Garage

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, User Interface

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Store and Purchases

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Store and Purchases

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** File System and Packages, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.personal_missions_30.state.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IntroKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "OPERATION_INTRO_VIEW", 
    "PM3_MAIN_INTRO_VIEW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.IntroKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.IntroKeys"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.LobbyState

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

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.LobbyState._LobbyState__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueWindowId, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.LobbyState"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration

### gui.impl.lobby.personal_missions_30.state.LobbyState._LobbyState__shouldDisposeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.LobbyState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.LobbyState._LobbyState__subscribeToWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.LobbyState"
}

**Additional Topics:** User Interface, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.LobbyState"
}

**Additional Topics:** User Interface, Events and Handlers, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.LobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.LobbyState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.LobbyState._onViewExternallyDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.LobbyState"
}

**Additional Topics:** User Interface, Damage and Destruction, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.LobbyState.addGuardTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.LobbyState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.LobbyState.addNavigationTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.LobbyState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.LobbyState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.LobbyState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.LobbyState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.LobbyState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.LobbyState.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.LobbyState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.LobbyState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.LobbyState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.LobbyState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.LobbyState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.LobbyState.goBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.LobbyState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.LobbyState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.LobbyState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.LobbyState.makeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitionType, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.LobbyState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.LobbyState.parentOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, childStateCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.LobbyState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.LobbyState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.LobbyState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.LobbyState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.LobbyState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.LobbyState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.LobbyState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.LobbyStateDescription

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

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.LobbyStateDescription"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.MainScreenState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ASSEMBLING", 
    "MISSIONS", 
    "PROGRESSION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.MainScreenState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.MainScreenState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.MissionCategory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ASSAULT", 
    "SNIPER", 
    "SUPPORT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.MissionCategory._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.MissionCategory"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.MissionsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getNavigationDescriptionTitle", 
    "_onEntered", 
    "getBackNavigationDescription", 
    "goTo", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.MissionsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.MissionsState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.MissionsState._getNavigationDescriptionTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.MissionsState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.MissionsState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.MissionsState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.MissionsState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.MissionsState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.MissionsState.goTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.MissionsState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.MissionsState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.MissionsState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.MissionsState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.MissionsState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.NavigationTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_Node__counter", 
    "execute", 
    "getPriority"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.BaseTransition"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.NavigationTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.NavigationTransition"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.NavigationTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.NavigationTransition"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.OperationState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ACTIVE", 
    "AVAILABLE", 
    "COMPLETED", 
    "COMPLETED_WITH_HONORS", 
    "LOCKED", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state.OperationState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.OperationState"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state.OverviewState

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

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.OverviewState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.OverviewState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.PERSONAL_MISSIONS_SUB_HANGAR_IS_READY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pmSubHangarIsReady

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.PM_BRANCH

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

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_PersonalMissions3EntryState__eventsCache", 
    "_PersonalMissions3EntryState__hangarSpace", 
    "_PersonalMissions3EntryState__onSpaceChanged", 
    "_getEvents", 
    "_onEntered", 
    "_onExited", 
    "getSubhangarStateGroupConfig", 
    "registerStates"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "helpers.events_handler.EventsHandler", 
    "gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider"
  ]
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState._PersonalMissions3EntryState__onSpaceChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state.PersonalMissions3State

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_PersonalMissions3State__appLoader", 
    "_PersonalMissions3State__eventsCache", 
    "_PersonalMissions3State__onAssemblingAnimationFinished", 
    "_PersonalMissions3State__onAssemblingAnimationStarted", 
    "_PersonalMissions3State__onAssemblingVideoFinished", 
    "_PersonalMissions3State__onCameraFlightFinished", 
    "_PersonalMissions3State__onCameraFlightStarted", 
    "_PersonalMissions3State__onEventsCacheSync", 
    "_getEvents", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "_onExited", 
    "getBackNavigationDescription", 
    "isAnimationPlayed", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams", 
    "setForceLeave"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state.PersonalMissions3State._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.PersonalMissions3State"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state.PersonalMissions3State._PersonalMissions3State__onAssemblingAnimationFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.PersonalMissions3State"
}

**Additional Topics:** Missions and Objectives, Animation, User Interface

### gui.impl.lobby.personal_missions_30.state.PersonalMissions3State._PersonalMissions3State__onAssemblingAnimationStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.PersonalMissions3State"
}

**Additional Topics:** Missions and Objectives, Animation, User Interface

### gui.impl.lobby.personal_missions_30.state.PersonalMissions3State._PersonalMissions3State__onAssemblingVideoFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stageNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.PersonalMissions3State"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state.PersonalMissions3State._PersonalMissions3State__onCameraFlightFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.PersonalMissions3State"
}

**Additional Topics:** Missions and Objectives, Camera and View, User Interface

### gui.impl.lobby.personal_missions_30.state.PersonalMissions3State._PersonalMissions3State__onCameraFlightStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.PersonalMissions3State"
}

**Additional Topics:** Missions and Objectives, Camera and View, User Interface

### gui.impl.lobby.personal_missions_30.state.PersonalMissions3State._PersonalMissions3State__onEventsCacheSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.PersonalMissions3State"
}

**Additional Topics:** Missions and Objectives, Client-Server Communication, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.state.PersonalMissions3State._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.PersonalMissions3State"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.personal_missions_30.state.PersonalMissions3State._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.PersonalMissions3State"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.PersonalMissions3State._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.PersonalMissions3State"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state.PersonalMissions3State._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.PersonalMissions3State"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state.PersonalMissions3State.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.PersonalMissions3State"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state.PersonalMissions3State.isAnimationPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.PersonalMissions3State"
}

**Additional Topics:** Missions and Objectives, Animation, User Interface

### gui.impl.lobby.personal_missions_30.state.PersonalMissions3State.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.PersonalMissions3State"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state.PersonalMissions3State.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.PersonalMissions3State"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state.PersonalMissions3State.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.PersonalMissions3State"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state.PersonalMissions3State.setForceLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.PersonalMissions3State"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state.ProgressionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_ProgressionState__eventsCache", 
    "_getNavigationDescriptionTitle", 
    "_onEntered", 
    "_onExited", 
    "goTo", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.state.ProgressionState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.ProgressionState"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.state.ProgressionState._getNavigationDescriptionTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.ProgressionState"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.state.ProgressionState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.ProgressionState"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.state.ProgressionState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.ProgressionState"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.state.ProgressionState.goTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.ProgressionState"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.state.ProgressionState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.ProgressionState"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.state.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.personal_missions_30.state.SoundsKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CAMPAIGNS_1_2_AMBIENT", 
    "CAMPAIGNS_1_2_EXIT", 
    "CAMPAIGNS_1_2_MUSIC", 
    "CAMPAIGN_3_ENTER", 
    "CAMPAIGN_3_EXIT", 
    "CAMPAIGN_SELECTOR_ENTER", 
    "CAMPAIGN_SELECTOR_EXIT", 
    "FROM_ASSEMBLING", 
    "PLAY_ANIMATION_EVENT", 
    "SWITCH_CAMERA_EVENT", 
    "TO_ASSEMBLING", 
    "VEHICLE_CLICK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.StateFlags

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

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.StylePreviewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto"
  ]
}

**Additional Topics:** User Interface, Vehicle Customization, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.StylePreviewState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.StylePreviewState"
}

**Additional Topics:** User Interface, Vehicle Customization, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.SubScopeSubLayerState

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

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.SubhangarStateGroupConfig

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

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.personal_missions_30.state.SubhangarStateGroupConfigProvider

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

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.personal_missions_30.state.SubhangarStateGroupConfigProvider.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.SubhangarStateGroupConfigProvider"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.personal_missions_30.state.SubhangarStateGroups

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

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.SubhangarStateGroups._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.SubhangarStateGroups"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.TransitionType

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

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.TransitionType._member_type_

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
  "owner_class": "gui.impl.lobby.personal_missions_30.state.TransitionType"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.UserMissionsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_UserMissionsState__findChildState", 
    "_UserMissionsState__onTabChanged", 
    "_getListeners", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "_onExited", 
    "compareParams", 
    "getBackNavigationDescription", 
    "goTo", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.UserMissionsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.UserMissionsState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.UserMissionsState._UserMissionsState__findChildState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.UserMissionsState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.UserMissionsState._UserMissionsState__onTabChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.UserMissionsState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.UserMissionsState._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.UserMissionsState"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.UserMissionsState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.UserMissionsState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.UserMissionsState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.UserMissionsState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.UserMissionsState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.UserMissionsState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.UserMissionsState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.UserMissionsState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.UserMissionsState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.UserMissionsState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.UserMissionsState.goTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.UserMissionsState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.UserMissionsState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.UserMissionsState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.UserMissionsState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.UserMissionsState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.UserMissionsState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.UserMissionsState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.VIEW_ALIAS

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

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.ViewKey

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

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.ViewLobbyState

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

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.ViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.ViewLobbyState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.ViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state.ViewLobbyState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.ViewStatus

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

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state._LoadingState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "STATE_ID", 
    "_LoadingState__appLoader", 
    "_LoadingState__eventsCache", 
    "_LoadingState__initAssemblingManager", 
    "_LoadingState__moveCamera", 
    "_LoadingState__onSubHangarReady", 
    "_LoadingState__onWindowStatusChanged", 
    "_LoadingState__uiLoader", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getEvents", 
    "_getListeners", 
    "_getNavigationDescriptionTitle", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "onLoaded"
  ], 
  "bases": [
    "gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state._LoadingState._LoadingState__initAssemblingManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state._LoadingState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state._LoadingState._LoadingState__moveCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state._LoadingState"
}

**Additional Topics:** Camera and View, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state._LoadingState._LoadingState__onSubHangarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state._LoadingState"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state._LoadingState._LoadingState__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state._LoadingState"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration

### gui.impl.lobby.personal_missions_30.state._LoadingState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state._LoadingState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state._LoadingState._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state._LoadingState"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state._LoadingState._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state._LoadingState"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state._LoadingState._getNavigationDescriptionTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state._LoadingState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state._LoadingState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state._LoadingState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state._LoadingState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state._LoadingState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state._LoadingState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state._LoadingState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state._LoadingState.onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state._LoadingState"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state._OPAQUE_BACKGROUND_ALPHA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_PersonalMissionsChildState__onMoreInfoRequested", 
    "_getNavigationDescriptionTitle", 
    "_onEntered", 
    "assemblingManager", 
    "getNavigationDescription", 
    "goBack", 
    "readyToEnter", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState._PersonalMissionsChildState__onMoreInfoRequested

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState._getNavigationDescriptionTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState.assemblingManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState.goBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState.readyToEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state._SpecialPM3Transition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_Node__counter", 
    "getPriority"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.NavigationTransition"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state._SpecialPM3Transition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.state._SpecialPM3Transition"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.canOpenOperationPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state.getBranchByOperationId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state.getBranchSortedPmOperations

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state.getCurrentOperationLastInstalledDetail

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state.getOperationStatus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.personal_missions_30.state.isIntroShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (intro, branchID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.openInfoPageScreen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.partial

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

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.showPM30IntroWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (force=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.personal_missions_30.state.showWithoutAwardListOperationIntroWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

## Relationships

- gui.impl.lobby.personal_missions_30.state._SpecialPM3Transition - **INHERITS** -> gui.lobby_state_machine.transitions.NavigationTransition (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state._SpecialPM3Transition - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state._SpecialPM3Transition.getPriority (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3State - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3State - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3State - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.PersonalMissions3State._PersonalMissions3State__onAssemblingVideoFinished (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3State - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.PersonalMissions3State._PersonalMissions3State__onCameraFlightStarted (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3State - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.PersonalMissions3State._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3State - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.PersonalMissions3State.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3State - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.PersonalMissions3State._PersonalMissions3State__onEventsCacheSync (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3State - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.PersonalMissions3State._getEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3State - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.PersonalMissions3State._PersonalMissions3State__onAssemblingAnimationFinished (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3State - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.PersonalMissions3State.registerStates (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3State - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.PersonalMissions3State.serializeParams (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3State - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.PersonalMissions3State._onExited (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3State - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.PersonalMissions3State.setForceLeave (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3State - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.PersonalMissions3State.isAnimationPlayed (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3State - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.PersonalMissions3State.getBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3State - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.PersonalMissions3State._PersonalMissions3State__onCameraFlightFinished (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3State - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.PersonalMissions3State._PersonalMissions3State__onAssemblingAnimationStarted (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3State - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.PersonalMissions3State._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3State - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.PersonalMissions3State._onEntered (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.OperationState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.OperationState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.OperationState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IntroKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.IntroKeys - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IntroKeys._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.state.CampaignSelectorState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.CampaignSelectorState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.CampaignSelectorState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.CampaignSelectorState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.CampaignSelectorState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.CampaignSelectorState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.CampaignSelectorState.getBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.CampaignSelectorState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.CampaignSelectorState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.ViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.ViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.ViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.ViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.ViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.NavigationTransition - **INHERITS** -> frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.NavigationTransition - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.NavigationTransition.execute (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.NavigationTransition - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.NavigationTransition.getPriority (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AnimationState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.AnimationState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AnimationState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.MissionsState - **INHERITS** -> gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.MissionsState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.MissionsState.getBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.MissionsState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.MissionsState.goTo (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.MissionsState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.MissionsState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.MissionsState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.MissionsState._getNavigationDescriptionTitle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.MissionsState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.MissionsState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.MissionsState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.MissionsState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.MissionsState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.MissionsState._onEntered (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.StylePreviewState - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.StylePreviewState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.StylePreviewState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.SoundsKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.HangarState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.HangarState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.HangarState.registerStates (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.HangarState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.HangarState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.HangarState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.HangarState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState._PersonalMissionsChildState__onMoreInfoRequested (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState.goBack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState._getNavigationDescriptionTitle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState.readyToEnter (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState.assemblingManager (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState._onEntered (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.MainScreenState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.MainScreenState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.MainScreenState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState - **INHERITS** -> gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState.getSubhangarStateGroupConfig (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState._PersonalMissions3EntryState__onSpaceChanged (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState._getEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState.registerStates (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState._onExited (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.PersonalMissions3EntryState._onEntered (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.HijackTransition - **INHERITS** -> gui.lobby_state_machine.transitions.GuardTransition (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.HijackTransition - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.HijackTransition.execute (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.HijackTransition - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.HijackTransition.getPriority (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.UserMissionsState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.UserMissionsState - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.UserMissionsState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.UserMissionsState._getListeners (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.UserMissionsState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.UserMissionsState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.UserMissionsState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.UserMissionsState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.UserMissionsState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.UserMissionsState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.UserMissionsState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.UserMissionsState.registerStates (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.UserMissionsState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.UserMissionsState._onExited (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.UserMissionsState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.UserMissionsState._UserMissionsState__onTabChanged (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.UserMissionsState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.UserMissionsState.compareParams (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.UserMissionsState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.UserMissionsState.getBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.UserMissionsState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.UserMissionsState.goTo (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.UserMissionsState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.UserMissionsState._UserMissionsState__findChildState (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.UserMissionsState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.UserMissionsState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.UserMissionsState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.UserMissionsState._onEntered (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.state.SubhangarStateGroupConfigProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.SubhangarStateGroupConfigProvider - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.SubhangarStateGroupConfigProvider.getSubhangarStateGroupConfig (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.EventsHandler._getListeners (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.EventsHandler._subscribe (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.EventsHandler._getEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.space (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.init (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.destroy (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.isPremium (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.spaceID (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.spacePath (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.inited (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.state.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.MissionCategory - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.MissionCategory - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.MissionCategory._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.SubhangarStateGroupConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.personal_missions_30.state.OverviewState - **INHERITS** -> gui.impl.lobby.vehicle_hub.states._VehicleHubChildState (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.OverviewState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.OverviewState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.LobbyState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.LobbyState.getMachine (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.LobbyState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.LobbyState.makeTransition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.LobbyState.getViewKey (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.LobbyState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.LobbyState.registerStates (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.LobbyState.compareParams (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.LobbyState.goTo (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.LobbyState.goBack (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.LobbyState.parentOf (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.LobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.state.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.state.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.state.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.state.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.state.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.state.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.state.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.state.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.state.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.state.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.state.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.state.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.state.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.state.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.state.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.state.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.state.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.state.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.AssemblingState - **INHERITS** -> gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.AssemblingState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingState.getBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingState.goTo (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingState._onExited (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingState._getNavigationDescriptionTitle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingState._onEntered (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state._LoadingState - **INHERITS** -> gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state._LoadingState - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state._LoadingState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state._LoadingState._getListeners (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state._LoadingState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state._LoadingState._LoadingState__onSubHangarReady (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state._LoadingState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state._LoadingState._getEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state._LoadingState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state._LoadingState._LoadingState__onWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state._LoadingState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state._LoadingState._onExited (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state._LoadingState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state._LoadingState._LoadingState__moveCamera (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state._LoadingState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state._LoadingState._LoadingState__initAssemblingManager (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state._LoadingState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state._LoadingState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state._LoadingState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state._LoadingState._getNavigationDescriptionTitle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state._LoadingState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state._LoadingState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state._LoadingState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state._LoadingState.onLoaded (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state._LoadingState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state._LoadingState._onEntered (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.state - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.state.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.SubhangarStateGroups - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.SubhangarStateGroups - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.SubhangarStateGroups._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.TransitionType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.TransitionType - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.TransitionType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.state.ProgressionState - **INHERITS** -> gui.impl.lobby.personal_missions_30.state._PersonalMissionsChildState (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.ProgressionState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.ProgressionState.goTo (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.ProgressionState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.ProgressionState._getNavigationDescriptionTitle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.ProgressionState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.ProgressionState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.ProgressionState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.ProgressionState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.ProgressionState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.ProgressionState._onExited (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.ProgressionState - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.ProgressionState._onEntered (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.LobbyStateDescription - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.LobbyStateDescription.Info (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager.switchCameraToFreeFarPosition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager.deactivateSelectableLogic (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager.startTopCameraAnimation (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__onMoveSpace (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__activateStage (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__getVehicleGOForOperation (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__onMouseOver3dScene (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__getStageAddition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager.onFocus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager.switchCameraToMainPosition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__activateAddition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__deactivateStage (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__deactivateStageFade (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager.switchCameraToFreePosition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager.deactivate (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager.isRewardAssemblingInProgress (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__deactivateAddition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager.isSwitchingToTopCameraNeeded (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager.changeVehicleGO (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager.setHangarProgressionStateOff (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager.init (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager.destroy (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager.switchCameraToTopPosition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager.isVehicleGOForOperationReady (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__switchByCameraName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager.assembleObtainedStages (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__setAndActivateVehicleGO (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager.getHangarOperationsManager (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager.activateSelectableLogic (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__activateStageFade (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager.getCameraEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__getStage (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager.switchCameraToStagePosition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager.deactivateVehicleGO (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__onAnimationFinished (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager.setRewardAssemblingInProgress (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__onVideoFinished (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager.assembleStage (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__notifyCursorOver3DScene (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager.getCameraManager (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__onCameraSwitched (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__activateStages (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager.inited (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager._AssemblingManager__activateVehicleGO (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager.setHangarProgressionStateOn (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.state.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.state.AssemblingManager.isSwitchingToFreeFarCameraNeeded (Runtime class dictionary)