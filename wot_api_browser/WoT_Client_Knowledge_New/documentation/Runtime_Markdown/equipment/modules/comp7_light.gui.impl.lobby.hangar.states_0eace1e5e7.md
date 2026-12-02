# comp7_light.gui.impl.lobby.hangar.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.hangar.states
- **Objects:** 172
- **Updated:** 2026-12-02 10:58:43

## Objects

### comp7_light.gui.impl.lobby.hangar.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/hangar/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "COMP7_LIGHT_HANGAR_ALIASES", 
    "Comp7LightAllVehiclesState", 
    "Comp7LightEasyTankEquipState", 
    "Comp7LightEquipmentLoadoutState", 
    "Comp7LightHangarState", 
    "Comp7LightIntroScreen", 
    "Comp7LightIntroState", 
    "Comp7LightLoadoutState", 
    "Comp7LightModeState", 
    "Comp7LightNoVehiclesScreen", 
    "Comp7LightNoVehiclesState", 
    "Comp7LightPrimeTimeState", 
    "Comp7LightProgressionState", 
    "Comp7LightRootHangarState", 
    "Comp7LightShellsLoadoutState", 
    "EasyTankEquipState", 
    "GuiImplViewLobbyState", 
    "HangarState", 
    "HijackTransition", 
    "IAppLoader", 
    "IComp7LightController", 
    "LobbyState", 
    "LobbyStateDescription", 
    "LobbyStateFlags", 
    "ProgressionMainView", 
    "R", 
    "SFViewLobbyState", 
    "ScopeTemplates", 
    "StateFlags", 
    "SubScopeSubLayerState", 
    "ViewKey", 
    "WeakMethodProxy", 
    "_", 
    "_Comp7LightLoadoutConfirmStatePrototype", 
    "_LoadoutConfirmStatePrototype", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "generateBasicLoadoutStateClasses", 
    "generateEasyTankEquipStates", 
    "logging", 
    "registerStates", 
    "registerTransitions", 
    "showComp7LightInfoPage", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.COMP7_LIGHT_HANGAR_ALIASES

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

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightAllVehiclesState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightAllVehiclesState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightAllVehiclesState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightAllVehiclesState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightAllVehiclesState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightAllVehiclesState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightAllVehiclesState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightEasyTankEquipState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightEasyTankEquipState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightEasyTankEquipState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightEquipmentLoadoutState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState", 
    "gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightEquipmentLoadoutState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightEquipmentLoadoutState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightHangarState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Comp7LightHangarState__appLoader", 
    "_Comp7LightHangarState__getView", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightHangarState._Comp7LightHangarState__getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightHangarState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightHangarState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightHangarState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightHangarState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightHangarState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_Comp7LightIntroScreen__comp7LightController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_calendarDayTooltipID", 
    "_modeController", 
    "_modelClazz", 
    "_onLoaded", 
    "_seasonNameClazz", 
    "_seasonStateClazz", 
    "_yearStateClazz"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen._calendarDayTooltipID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen._modelClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen._seasonNameClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen._seasonStateClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen._yearStateClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroState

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
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightLoadoutState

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
    "gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightLoadoutState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightLoadoutState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightLoadoutState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightLoadoutState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightLoadoutState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightLoadoutState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Comp7LightModeState__comp7LightController", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_hijackTransitionCondition", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState._hijackTransitionCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_Comp7LightNoVehiclesScreen__comp7LightController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_calendarDayTooltipID", 
    "_errorReasonClazz", 
    "_modeController", 
    "_modelClazz", 
    "_seasonNameClazz", 
    "_seasonStateClazz", 
    "_yearStateClazz"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen._calendarDayTooltipID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen._errorReasonClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen._modelClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen._seasonNameClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen._seasonStateClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen._yearStateClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesState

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
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightPrimeTimeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightPrimeTimeState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightPrimeTimeState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightPrimeTimeState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightPrimeTimeState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightProgressionState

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
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightProgressionState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightProgressionState"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightProgressionState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightProgressionState"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightRootHangarState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightRootHangarState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightRootHangarState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightRootHangarState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightRootHangarState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightShellsLoadoutState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState", 
    "gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype"
  ]
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightShellsLoadoutState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightShellsLoadoutState"
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.EasyTankEquipState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.states.EasyTankEquipState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.EasyTankEquipState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_focusView", 
    "_getViewLoadCtx", 
    "_getViewLoadParams", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._focusView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._getViewLoadParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.HangarState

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

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.HangarState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.HangarState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.HangarState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.HangarState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.HangarState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.HangarState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.HijackTransition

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

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.HijackTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.HijackTransition"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.HijackTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.HijackTransition"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader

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

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, User Interface

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Progression and Economy

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Store and Purchases

### comp7_light.gui.impl.lobby.hangar.states.LobbyState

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

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.LobbyState._LobbyState__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueWindowId, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage, Platform and System Integration

### comp7_light.gui.impl.lobby.hangar.states.LobbyState._LobbyState__shouldDisposeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.LobbyState._LobbyState__subscribeToWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.LobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.LobbyState._onViewExternallyDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Damage and Destruction, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.LobbyState.addGuardTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.LobbyState.addNavigationTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.LobbyState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.LobbyState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.LobbyState.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.LobbyState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.LobbyState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.LobbyState.goBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.LobbyState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.LobbyState.makeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitionType, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.LobbyState.parentOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, childStateCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.LobbyState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.LobbyState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.LobbyState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.LobbyStateDescription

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

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyStateDescription"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.LobbyStateFlags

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

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_ProgressionMainView__loadersMap", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "currentPresenter", 
    "loadProgression", 
    "switchSubView", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView._ProgressionMainView__loadersMap

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView"
}

**Additional Topics:** User Interface, Crew and Skills, Hangar and Garage, Progression and Economy

### comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView.currentPresenter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView.loadProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView.switchSubView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Hangar and Garage, Progression and Economy

### comp7_light.gui.impl.lobby.hangar.states.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Hangar and Garage, Resources and Configuration

### comp7_light.gui.impl.lobby.hangar.states.SFViewLobbyState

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

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.SFViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.SFViewLobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.SFViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.SFViewLobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.StateFlags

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

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState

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

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.ViewKey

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

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.WeakMethodProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states._

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState", 
    "gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states._._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states._"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states._Comp7LightLoadoutConfirmStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "STATE_ID"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LoadoutConfirmStatePrototype__forwardEvent", 
    "_LoadoutConfirmStatePrototype__loadoutController", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "waitForResult"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._LoadoutConfirmStatePrototype__forwardEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype.waitForResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states._logger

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

**Additional Topics:** User Interface, Hangar and Garage, Logging and Diagnostics

### comp7_light.gui.impl.lobby.hangar.states.generateBasicLoadoutStateClasses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.generateEasyTankEquipStates

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.states.showComp7LightInfoPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

## Relationships

- comp7_light.gui.impl.lobby.hangar.states.Comp7LightShellsLoadoutState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightShellsLoadoutState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightShellsLoadoutState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightShellsLoadoutState._PARENT_CLS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.COMP7_LIGHT_HANGAR_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightAllVehiclesState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightAllVehiclesState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightAllVehiclesState._PARENT_CLS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightAllVehiclesState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightAllVehiclesState.getNavigationDescription (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightAllVehiclesState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightAllVehiclesState._onEntered (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states._Comp7LightLoadoutConfirmStatePrototype - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.LobbyStateFlags - **INHERITS** -> frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightProgressionState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightProgressionState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightProgressionState._PARENT_CLS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightProgressionState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightProgressionState.getNavigationDescription (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroState._PARENT_CLS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroState.getNavigationDescription (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightHangarState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightHangarState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightHangarState._Comp7LightHangarState__getView (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightHangarState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightHangarState.registerStates (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightHangarState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightHangarState._PARENT_CLS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState._hijackTransitionCondition (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState.registerStates (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState.registerTransitions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState._PARENT_CLS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView.createToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView.currentPresenter (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView._ProgressionMainView__loadersMap (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView.switchSubView (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView.loadProgression (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.HijackTransition - **INHERITS** -> gui.lobby_state_machine.transitions.GuardTransition (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.HijackTransition - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.HijackTransition.execute (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.HijackTransition - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.HijackTransition.getPriority (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen - **INHERITS** -> comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen._seasonNameClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen._modeController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen._calendarDayTooltipID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen._yearStateClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen._seasonStateClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen._modelClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen._errorReasonClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightPrimeTimeState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightPrimeTimeState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightPrimeTimeState._PARENT_CLS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightPrimeTimeState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightPrimeTimeState.getNavigationDescription (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightEasyTankEquipState - **INHERITS** -> gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightEasyTankEquipState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightEasyTankEquipState._PARENT_CLS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightLoadoutState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightLoadoutState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightLoadoutState.registerStates (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightLoadoutState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightLoadoutState.registerTransitions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightLoadoutState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightLoadoutState._PARENT_CLS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.LobbyState.getMachine (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.LobbyState.serializeParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.LobbyState.makeTransition (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.LobbyState.getViewKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.LobbyState.registerTransitions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.LobbyState.registerStates (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.LobbyState.compareParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.LobbyState.goTo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.LobbyState.getNavigationDescription (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.LobbyState.goBack (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.LobbyState.addGuardTransition (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.LobbyState.addNavigationTransition (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.LobbyState.parentOf (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.LobbyState._onEntered (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._LoadoutConfirmStatePrototype__forwardEvent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype.getNavigationDescription (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype.waitForResult (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._onExited (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._onEntered (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightRootHangarState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightRootHangarState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightRootHangarState._PARENT_CLS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightRootHangarState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightRootHangarState._onEntered (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen - **INHERITS** -> comp7_core.gui.impl.lobby.intro_screen.IntroScreen (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen._seasonNameClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen._modeController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen._calendarDayTooltipID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen._yearStateClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen._seasonStateClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen._modelClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen._onLoaded (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.WeakMethodProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states._ - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states._ - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states._ - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states._._PARENT_CLS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesState._PARENT_CLS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesState.getNavigationDescription (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.hangar.states.EasyTankEquipState - **INHERITS** -> gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.EasyTankEquipState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.EasyTankEquipState._PARENT_CLS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.SFViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.SFViewLobbyState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.SFViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.SFViewLobbyState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.SFViewLobbyState._onEntered (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.hangar.states - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightEquipmentLoadoutState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightEquipmentLoadoutState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightEquipmentLoadoutState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.Comp7LightEquipmentLoadoutState._PARENT_CLS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IAppLoader.changeSpace (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IAppLoader.getWaitingWorker (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IAppLoader.createBattle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IAppLoader.switchAccountEntity (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IAppLoader.attachCursor (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IAppLoader.getAppStateID (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IAppLoader.fini (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IAppLoader.createLobby (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IAppLoader.detachCursor (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IAppLoader.showLobby (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IAppLoader.getSpaceID (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IAppLoader.syncCursor (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IAppLoader.destroyLobby (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IAppLoader.getDefBattleApp (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IAppLoader.init (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IAppLoader.getApp (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IAppLoader.handleKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.IAppLoader.destroyBattle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.LobbyStateDescription - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.LobbyStateDescription.Info (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.HangarState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.HangarState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.HangarState.registerStates (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.HangarState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.HangarState.registerTransitions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.HangarState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.states.HangarState._PARENT_CLS (Runtime class dictionary)