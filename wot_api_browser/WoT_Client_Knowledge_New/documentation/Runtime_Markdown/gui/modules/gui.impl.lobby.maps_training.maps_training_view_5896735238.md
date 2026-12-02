# gui.impl.lobby.maps_training.maps_training_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.maps_training.maps_training_view
- **Objects:** 350
- **Updated:** 2026-12-02 11:12:35

## Objects

### gui.impl.lobby.maps_training.maps_training_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/maps_training/maps_training_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ArenaType", 
    "BigWorld", 
    "CachedBlur", 
    "CameraMovementStates", 
    "ClientSelectableCameraObject", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "GUI_SETTINGS", 
    "IGlobalListener", 
    "IHangarSpace", 
    "IItemsCache", 
    "ILobbyContext", 
    "IMapsTrainingController", 
    "MAPS_TRAINING_SOUND_SPACE", 
    "MapsTrainingBaseView", 
    "MapsTrainingGroupModel", 
    "MapsTrainingMapModel", 
    "MapsTrainingMinimapPoint", 
    "MapsTrainingScenarioModel", 
    "MapsTrainingView", 
    "MapsTrainingViewModel", 
    "Math", 
    "Point", 
    "R", 
    "SCENARIO_INDEXES", 
    "Scenario", 
    "ScenarioTooltip", 
    "StateIdsObserver", 
    "TacticalMapsConfigReader", 
    "TankNodeNames", 
    "Team", 
    "VEHICLE_CLASSES_ORDER", 
    "VEHICLE_TYPE", 
    "VIEW_ALIAS", 
    "Vehicle", 
    "Waiting", 
    "_MapsTrainingStatesObserver", 
    "backport", 
    "dependency", 
    "events", 
    "fillMenuSharedItems", 
    "g_currentPreviewVehicle", 
    "g_eventBus", 
    "getDefaultBonusPacker", 
    "getLobbyStateMachine", 
    "getNonQuestBonuses", 
    "getViewProjectionMatrix", 
    "navigateTo", 
    "vehicles"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.CameraMovementStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FROM_OBJECT", 
    "MOVING_TO_OBJECT", 
    "ON_OBJECT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Equipment and Consumables, Vehicle Physics and Movement

### gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject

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

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.deselectAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.onDeselect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.onSelect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.switchCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.IGlobalListener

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.maps_training.maps_training_view.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IGlobalListener"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IGlobalListener"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IGlobalListener"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.maps_training.maps_training_view.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.IGlobalListener"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.maps_training.maps_training_view.MAPS_TRAINING_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getGroupId", 
    "getGroupTitle", 
    "getIsGroupDisabled", 
    "setGroupId", 
    "setGroupTitle", 
    "setIsGroupDisabled"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel.getGroupId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel.getGroupTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel.getIsGroupDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel.setGroupId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel.setGroupTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel.setIsGroupDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getGroupId", 
    "getId", 
    "getImage", 
    "getIsCompleted", 
    "getIsEnabled", 
    "getTitle", 
    "setGroupId", 
    "setId", 
    "setImage", 
    "setIsCompleted", 
    "setIsEnabled", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.getGroupId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.getIsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.getIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.setGroupId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.setImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.setIsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.setIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "POINT_TYPE_BASE", 
    "POINT_TYPE_DEFAULT", 
    "POINT_TYPE_ENEMY_BASE", 
    "_initialize", 
    "getId", 
    "getIsLeft", 
    "getIsShowTooltip", 
    "getPositionX", 
    "getPositionY", 
    "getTextKeys", 
    "getTextKeysType", 
    "getTooltipImage", 
    "getType", 
    "setId", 
    "setIsLeft", 
    "setIsShowTooltip", 
    "setPositionX", 
    "setPositionY", 
    "setTextKeys", 
    "setTooltipImage", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getIsLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getIsShowTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getPositionX

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getPositionY

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getTextKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD, Localization and Text

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getTextKeysType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD, Localization and Text

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getTooltipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setIsLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setIsShowTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setPositionX

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setPositionY

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setTextKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD, Localization and Text

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setTooltipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.lobby.maps_training.maps_training_view.Scenario

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Scenario(team, vehicleType)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "team", 
    "vehicleType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Scenario._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Scenario object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Scenario"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.Scenario._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Scenario object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Scenario"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.ScenarioTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.ScenarioTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ScenarioTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.ScenarioTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.ScenarioTooltip"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.impl.lobby.maps_training.maps_training_view.TankNodeNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "CHASSIS_MID_TRAIL", 
    "GUI", 
    "GUN_FIRE", 
    "GUN_INCLINATION", 
    "GUN_JOINT", 
    "GUN_RECOIL", 
    "GUN_RECOIL_L", 
    "GUN_RECOIL_R", 
    "HULL_FIRE_1", 
    "HULL_SWINGING", 
    "TRACK_LEFT_FRONT", 
    "TRACK_LEFT_MID", 
    "TRACK_LEFT_REAR", 
    "TRACK_LEFT_UP_FRONT", 
    "TRACK_LEFT_UP_REAR", 
    "TRACK_RIGHT_FRONT", 
    "TRACK_RIGHT_MID", 
    "TRACK_RIGHT_REAR", 
    "TRACK_RIGHT_UP_FRONT", 
    "TRACK_RIGHT_UP_REAR", 
    "TURRET_JOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles, XML and Game Configuration

### gui.impl.lobby.maps_training.maps_training_view.Vehicle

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__getStateLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Python API and Object Model, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.activeInNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.calcCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getCrewBySkillLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getRentPackageActionPrc

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Turrets and Guns, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Turrets and Guns

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Turrets and Guns, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.installPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isDisabledInPremIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isDisabledInRoaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isModeHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOnlyForComp7Battles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOnlyForEventBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRoleSlotActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRotationApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.modelState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentExpiryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Turrets and Guns, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.maps_training_view.getDefaultBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_view.getViewProjectionMatrix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

## Relationships

- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel.getGroupTitle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel.setIsGroupDisabled (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel.getGroupId (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel.getIsGroupDisabled (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel.setGroupId (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingGroupModel.setGroupTitle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.CameraMovementStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.getGroupId (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.setIsEnabled (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.getIsCompleted (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.setIsCompleted (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.setImage (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.getIsEnabled (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.getId (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.setGroupId (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.setId (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMapModel.getImage (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.typeDescr (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasTurrets (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.roleLabel (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.radio (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.lastCrew (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle._getShortInfo (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isGroupReady (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isLocked (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.roleActions (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.consumables (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.settings (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.gun (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.initCrew (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getAnchors (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.clanLock (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.optDevices (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.postProgression (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.tags (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle._buildCrew (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.searchableUserName (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isSelected (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.mayRent (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.miscAttrs (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.setOutfits (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isEvent (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isPurchased (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.chassis (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.bonuses (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle._compare (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.buyPrices (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.canSell (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isWotPlus (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.turret (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isInBattle (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.lock (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isCollectible (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.type (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.engine (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isInUnit (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.iconContour (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.battleBoosters (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.repairCost (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.setupLayouts (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getMechanics (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.discountPercentage (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasConsumables (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isScout (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.restorePrice (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.longUserName (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isXPToTman (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.setCustomState (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasStyle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.typeUserName (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.clearCustomState (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.mayPurchase (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasOutfit (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isFavorite (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.iconSmall (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasLockMode (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isObserver (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.unlockedBy (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.canTradeIn (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isExternalRent (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isBroken (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.crew (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRented (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isSecret (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentCompensation (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.name (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.level (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.canTradeOff (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getRentPackage (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isPremium (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.groupIDs (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isTelecom (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isUnique (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.health (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.invID (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRentable (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasShells (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle._getDescriptor (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isFullyElite (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.modules (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.outfits (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.iconUnique (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.minRentDuration (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getShopIcon (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.xp (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.shells (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isDisabled (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.mayRestore (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isCrewFull (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle._mayPurchase (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getState (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAlive (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.compactDescr (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.battleAbilities (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isElite (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isSpecial (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.fuelTank (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.fullDescription (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentPackages (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.copyCrew (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.crewIndices (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle._sortByType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.hasCrew (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getCustomState (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.modelState (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.role (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isModeHidden (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.minRentPrice (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.icon (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.userName (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getOutfit (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.installPostProgression (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.shortUserName (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.maps_training.maps_training_view.TankNodeNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getTextKeysType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setTooltipImage (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setTextKeys (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getIsShowTooltip (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setIsLeft (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getTooltipImage (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setPositionY (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setPositionX (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getTextKeys (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getPositionX (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getId (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setIsShowTooltip (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.setId (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getPositionY (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingMinimapPoint.getIsLeft (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.impl.lobby.maps_training.maps_training_view.ScenarioTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.ScenarioTooltip - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ScenarioTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ScenarioTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.ScenarioTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject - **INHERITS** -> ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.state (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ClientSelectableCameraObject.setState (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Scenario - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.Scenario - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Scenario._make (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Scenario - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Scenario._replace (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Scenario - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Scenario.vehicleType (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Scenario - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Scenario._asdict (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Scenario - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Scenario.team (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view._MapsTrainingStatesObserver - **INHERITS** -> frameworks_common.state_machine.observers.StateIdsObserver (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view._MapsTrainingStatesObserver - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view._MapsTrainingStatesObserver.onEnterState (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView.viewModel (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView._finalize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView._onMoveSpace (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView._onMouseOver3dScene (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingBaseView._addListeners (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.space (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.init (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.destroy (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.isPremium (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.spaceID (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.spacePath (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.inited (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.impl.lobby.maps_training.maps_training_view - **IMPORTS** -> ArenaType (Runtime module namespace reference)
- gui.impl.lobby.maps_training.maps_training_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.maps_training.maps_training_view - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.impl.lobby.maps_training.maps_training_view.TacticalMapsConfigReader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.TacticalMapsConfigReader - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.TacticalMapsConfigReader.readXml (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.setVehicleType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.setIsComplete (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.setScenarioNum (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.setTeam (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.getTeam (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.getIsComplete (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.getScenarioNum (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingScenarioModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.impl.lobby.maps_training.maps_training_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Team - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.Team - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Team._make (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Team - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Team.scenarioPoints (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Team - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Team._asdict (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Team - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Team._replace (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Team - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Team.tooltipImage (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Team - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Team.position (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Team - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Team.isLeft (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.StateIdsObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.StateIdsObserver - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.StateIdsObserver.isObservingState (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.StateIdsObserver - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.StateIdsObserver.getStateIDs (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.CachedBlur - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.CachedBlur.addRect (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.CachedBlur.enable (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.CachedBlur._CachedBlur__updateRects (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.CachedBlur.removeRect (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.CachedBlur - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.CachedBlur.enabled (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.CachedBlur.fini (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.CachedBlur.disable (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.CachedBlur.changeRect (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.CachedBlur - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.CachedBlur.config (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **INHERITS** -> gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__getVehicleForScenario (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__onBlurRectUpdated (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__updateSelectedScenario (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__switchCamera (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__onClose (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__onScenarioSelect (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__onPreviewVehicleChanged (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__onNavigationChanged (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__getScenarioConfig (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__checkCamera (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView.worldToScreenPos (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__tick (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__updateMenuItems (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__updateAllSelections (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__updateMarkerPosition (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__onSelect (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._finalize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__fillData (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__onBack (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__filterChangeHandler (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__createPointModel (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._getEvents (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__getRewards (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__updateSelectedMap (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__selectScenario (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__fillBonusArray (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__initFromCtx (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__getTargets (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__onPreviewVehicleChangeStarted (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingView._MapsTrainingView__clickInfoHandler (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.isMapsTrainingPrbActive (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.selectMapsTrainingMode (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.setSelectedTeam (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.showMapsTrainingQueue (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.isValid (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.getSelectedTeam (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.isMapsTrainingEnabled (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.getSelectedMap (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.requestInitialDataFromServer (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.setSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.reset (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.setExitSoundState (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.preferences (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.getSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.onExit (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.onEnter (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.getConfig (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.selectRandomMode (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.setSelectedMap (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.getPageCtx (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.IMapsTrainingController.updateSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.setModeId (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getSelectedMapModelType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getMaps (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.setIncompleteFilter (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.selectedMapModel (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getMenuItemsType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getIsMapSelected (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.setMaps (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.vehicleMarker (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getModeName (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.setTitleFilter (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getGroups (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getTitleFilter (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.setModeName (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getMenuItems (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getMapsType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.setMenuItems (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.setIsDataLoaded (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getIsDataLoaded (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getVehicleMarkerType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getGroupsType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.setGroups (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getModeId (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.setIsMapSelected (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.MapsTrainingViewModel.getIncompleteFilter (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Point - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.Point - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Point._make (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Point - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Point._replace (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Point - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Point._asdict (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Point - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Point.id (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Point - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Point.tooltipImage (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Point - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Point.textKeys (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Point - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Point.isLeft (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view.Point - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_view.Point.position (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_view - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.impl.lobby.maps_training.maps_training_view.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.maps_training.maps_training_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_view.Event - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_view.Event.clear (Runtime class dictionary)