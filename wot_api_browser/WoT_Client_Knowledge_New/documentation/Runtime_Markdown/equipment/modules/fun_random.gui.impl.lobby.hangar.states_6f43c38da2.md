# fun_random.gui.impl.lobby.hangar.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.impl.lobby.hangar.states
- **Objects:** 117
- **Updated:** 2026-12-02 10:59:45

## Objects

### fun_random.gui.impl.lobby.hangar.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "DefaultFunRandomHangarState", 
    "FUNRANDOM_ALIASES", 
    "FunRandomHangarState", 
    "FunRandomLoadoutState", 
    "FunRandomShellsLoadoutState", 
    "FunSubModeImpl", 
    "FunSubModesWatcher", 
    "HangarState", 
    "HijackTransition", 
    "IFunRandomController", 
    "R", 
    "SFViewLobbyState", 
    "SubScopeSubLayerState", 
    "TransitionType", 
    "ViewKey", 
    "WeakMethodProxy", 
    "_", 
    "_ConsumablesLoadoutStatePrototype", 
    "_EquipmentLoadoutStatePrototype", 
    "_FunRandomConsumablesLoadoutStatePrototype", 
    "_FunRandomEquipmentLoadoutStatePrototype", 
    "_FunRandomInstructionsLoadoutStatePrototype", 
    "_FunRandomLoadoutConfirmStateProto", 
    "_FunRandomLoadoutStateProto", 
    "_FunRandomShellsLoadoutStatePrototype", 
    "_HangarStateProto", 
    "_InstructionsLoadoutStatePrototype", 
    "_LoadoutConfirmStatePrototype", 
    "_LoadoutStatePrototype", 
    "_ShellsLoadoutStatePrototype", 
    "absolute_import", 
    "dependency", 
    "generateBasicHangarStateClasses", 
    "generateBasicLoadoutStateClasses", 
    "hasDesiredSubMode", 
    "registerStates", 
    "registerTransitions", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.DefaultFunRandomHangarState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._DefaultHangarStatePrototype"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.DefaultFunRandomHangarState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.DefaultFunRandomHangarState"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.FUNRANDOM_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "FUN_POST_BATTLE_RESULTS", 
    "FUN_PROGRESSION", 
    "FUN_RANDOM_ENTRY_POINT", 
    "FUN_RANDOM_HANGAR", 
    "FUN_RANDOM_PRIME_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.FunRandomHangarState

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
    "fun_random.gui.impl.lobby.hangar.states._HangarStateProto"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.FunRandomHangarState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunRandomHangarState"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.FunRandomHangarState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunRandomHangarState"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.FunRandomHangarState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunRandomHangarState"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.FunRandomLoadoutState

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
    "fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.FunRandomLoadoutState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunRandomLoadoutState"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.FunRandomLoadoutState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunRandomLoadoutState"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.FunRandomLoadoutState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunRandomLoadoutState"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.FunRandomShellsLoadoutState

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
    "fun_random.gui.impl.lobby.hangar.states._FunRandomShellsLoadoutStatePrototype"
  ]
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.FunRandomShellsLoadoutState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunRandomShellsLoadoutState"
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.FunSubModeImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "DEV_TEST", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.getBattleSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.getDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.getSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.getSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.getSubModesStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.showCommonInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.showSubModeInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.showSubModesInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.startSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.startSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.startSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.stopSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.stopSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.stopSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.HangarState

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

### fun_random.gui.impl.lobby.hangar.states.HangarState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.HangarState"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.HangarState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.HangarState"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.HangarState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.HangarState"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.HijackTransition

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

### fun_random.gui.impl.lobby.hangar.states.HijackTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.HijackTransition"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.HijackTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.HijackTransition"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "IFunHiddenVehicles", 
    "IFunNotifications", 
    "IFunProgressions", 
    "IFunSubModesHolder", 
    "IFunSubModesInfo", 
    "IFunSubSystem", 
    "IFunSubscription", 
    "getConfigurationModel", 
    "getSettings", 
    "hiddenVehicles", 
    "isEnabled", 
    "isFunRandomPrbActive", 
    "isOnlyFunRandomVehicle", 
    "notifications", 
    "progressions", 
    "selectFunRandomBattle", 
    "setDesiredSubModeID", 
    "subModesHolder", 
    "subModesInfo", 
    "subscription"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.IFunHiddenVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.IFunNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Social Features and Communication

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.IFunProgressions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.IFunSubModesHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.IFunSubModesInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.IFunSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Platform and System Integration

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.IFunSubscription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.getConfigurationModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Entities and Components, User Interface

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.hiddenVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.isFunRandomPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.isOnlyFunRandomVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.notifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Social Features and Communication

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.progressions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Progression and Economy

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.setDesiredSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.subModesHolder

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.subModesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.IFunRandomController.subscription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.R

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

### fun_random.gui.impl.lobby.hangar.states.SFViewLobbyState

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

### fun_random.gui.impl.lobby.hangar.states.SFViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.SFViewLobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.SFViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.SFViewLobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState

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

### fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.TransitionType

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

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.TransitionType._member_type_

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
  "owner_class": "fun_random.gui.impl.lobby.hangar.states.TransitionType"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### fun_random.gui.impl.lobby.hangar.states.ViewKey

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

### fun_random.gui.impl.lobby.hangar.states.WeakMethodProxy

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

### fun_random.gui.impl.lobby.hangar.states._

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
    "fun_random.gui.impl.lobby.hangar.states._FunRandomConsumablesLoadoutStatePrototype"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._ConsumablesLoadoutStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getNavigationDescription", 
    "isStateReachable"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._ConsumablesLoadoutStatePrototype.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._ConsumablesLoadoutStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._ConsumablesLoadoutStatePrototype.isStateReachable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._ConsumablesLoadoutStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._EquipmentLoadoutStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getNavigationDescription", 
    "isStateReachable"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._EquipmentLoadoutStatePrototype.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._EquipmentLoadoutStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._EquipmentLoadoutStatePrototype.isStateReachable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._EquipmentLoadoutStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._FunRandomConsumablesLoadoutStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isStateReachable"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._FunRandomConsumablesLoadoutStatePrototype.isStateReachable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._FunRandomConsumablesLoadoutStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._FunRandomEquipmentLoadoutStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isStateReachable"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._FunRandomEquipmentLoadoutStatePrototype.isStateReachable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._FunRandomEquipmentLoadoutStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._FunRandomInstructionsLoadoutStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isStateReachable"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._InstructionsLoadoutStatePrototype", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._FunRandomInstructionsLoadoutStatePrototype.isStateReachable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._FunRandomInstructionsLoadoutStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutConfirmStateProto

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

### fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_FunRandomLoadoutStateProto__invalidateSubMode", 
    "_onEntered", 
    "_onExited"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto._FunRandomLoadoutStateProto__invalidateSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Security and Validation

### fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._FunRandomShellsLoadoutStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isStateReachable"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._FunRandomShellsLoadoutStatePrototype.isStateReachable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._FunRandomShellsLoadoutStatePrototype"
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._HangarStateProto

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_HangarStateProto__funRandomController", 
    "_HangarStateProto__hijackTransitionCondition", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._HangarStateProto._HangarStateProto__hijackTransitionCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._HangarStateProto"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._HangarStateProto.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._HangarStateProto"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._InstructionsLoadoutStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getNavigationDescription", 
    "isStateReachable"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._InstructionsLoadoutStatePrototype.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._InstructionsLoadoutStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._InstructionsLoadoutStatePrototype.isStateReachable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._InstructionsLoadoutStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype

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

### fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._LoadoutConfirmStatePrototype__forwardEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype.waitForResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._LoadoutStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_LoadoutStatePrototype__loadoutController", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._LoadoutStatePrototype._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._LoadoutStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._LoadoutStatePrototype._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._LoadoutStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._LoadoutStatePrototype.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._LoadoutStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._ShellsLoadoutStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getNavigationDescription", 
    "isStateReachable"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._ShellsLoadoutStatePrototype.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._ShellsLoadoutStatePrototype"
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states._ShellsLoadoutStatePrototype.isStateReachable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.states._ShellsLoadoutStatePrototype"
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.generateBasicHangarStateClasses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.generateBasicLoadoutStateClasses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.hasDesiredSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

## Relationships

- fun_random.gui.impl.lobby.hangar.states.FunRandomShellsLoadoutState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.FunRandomShellsLoadoutState - **INHERITS** -> fun_random.gui.impl.lobby.hangar.states._FunRandomShellsLoadoutStatePrototype (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.FunRandomShellsLoadoutState - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.FunRandomShellsLoadoutState._PARENT_CLS (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunRandomHangarState - **INHERITS** -> fun_random.gui.impl.lobby.hangar.states._HangarStateProto (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.FunRandomHangarState - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.FunRandomHangarState.registerStates (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunRandomHangarState - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.FunRandomHangarState.registerTransitions (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunRandomHangarState - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.FunRandomHangarState._PARENT_CLS (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModeImpl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._FunRandomShellsLoadoutStatePrototype - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._FunRandomShellsLoadoutStatePrototype - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._FunRandomShellsLoadoutStatePrototype - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states._FunRandomShellsLoadoutStatePrototype.isStateReachable (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutConfirmStateProto - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.FunRandomLoadoutState - **INHERITS** -> fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.FunRandomLoadoutState - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.FunRandomLoadoutState.registerStates (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunRandomLoadoutState - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.FunRandomLoadoutState.registerTransitions (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunRandomLoadoutState - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.FunRandomLoadoutState._PARENT_CLS (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.DefaultFunRandomHangarState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._DefaultHangarStatePrototype (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.DefaultFunRandomHangarState - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.DefaultFunRandomHangarState._PARENT_CLS (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FUNRANDOM_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.SFViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.SFViewLobbyState - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.SFViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.SFViewLobbyState - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.SFViewLobbyState._onEntered (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._InstructionsLoadoutStatePrototype - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._InstructionsLoadoutStatePrototype - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states._InstructionsLoadoutStatePrototype.isStateReachable (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._InstructionsLoadoutStatePrototype - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states._InstructionsLoadoutStatePrototype.getNavigationDescription (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._ - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._ - **INHERITS** -> fun_random.gui.impl.lobby.hangar.states._FunRandomConsumablesLoadoutStatePrototype (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._ - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states._._PARENT_CLS (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.IFunRandomController.IFunHiddenVehicles (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.IFunRandomController.IFunProgressions (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.IFunRandomController.IFunSubModesInfo (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.IFunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.states.IFunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.IFunRandomController.IFunSubModesHolder (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.states.IFunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.states.IFunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.states.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.states.IFunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.IFunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.IFunRandomController.IFunSubscription (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.IFunRandomController.IFunSubSystem (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.IFunRandomController.IFunNotifications (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.states.IFunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.states.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._LoadoutStatePrototype - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._LoadoutStatePrototype - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states._LoadoutStatePrototype.getNavigationDescription (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._LoadoutStatePrototype - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states._LoadoutStatePrototype._onExited (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._LoadoutStatePrototype - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states._LoadoutStatePrototype._onEntered (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._ShellsLoadoutStatePrototype - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._ShellsLoadoutStatePrototype - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states._ShellsLoadoutStatePrototype.isStateReachable (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._ShellsLoadoutStatePrototype - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states._ShellsLoadoutStatePrototype.getNavigationDescription (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.TransitionType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.TransitionType - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.TransitionType._member_type_ (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._FunRandomInstructionsLoadoutStatePrototype - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._InstructionsLoadoutStatePrototype (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._FunRandomInstructionsLoadoutStatePrototype - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._FunRandomInstructionsLoadoutStatePrototype - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states._FunRandomInstructionsLoadoutStatePrototype.isStateReachable (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._FunRandomConsumablesLoadoutStatePrototype - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._FunRandomConsumablesLoadoutStatePrototype - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._FunRandomConsumablesLoadoutStatePrototype - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states._FunRandomConsumablesLoadoutStatePrototype.isStateReachable (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._EquipmentLoadoutStatePrototype - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._EquipmentLoadoutStatePrototype - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states._EquipmentLoadoutStatePrototype.isStateReachable (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._EquipmentLoadoutStatePrototype - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states._EquipmentLoadoutStatePrototype.getNavigationDescription (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._HangarStateProto - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._HangarStateProto - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states._HangarStateProto._HangarStateProto__hijackTransitionCondition (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._HangarStateProto - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states._HangarStateProto.registerTransitions (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.HangarState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.HangarState - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.HangarState.registerStates (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.HangarState - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.HangarState.registerTransitions (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.HangarState - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.HangarState._PARENT_CLS (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto._FunRandomLoadoutStateProto__invalidateSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto._onExited (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states._FunRandomLoadoutStateProto._onEntered (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._ConsumablesLoadoutStatePrototype - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._ConsumablesLoadoutStatePrototype - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states._ConsumablesLoadoutStatePrototype.isStateReachable (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._ConsumablesLoadoutStatePrototype - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states._ConsumablesLoadoutStatePrototype.getNavigationDescription (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._LoadoutConfirmStatePrototype__forwardEvent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype.getNavigationDescription (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype.waitForResult (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._onExited (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._onEntered (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.WeakMethodProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._FunRandomEquipmentLoadoutStatePrototype - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._FunRandomEquipmentLoadoutStatePrototype - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states._FunRandomEquipmentLoadoutStatePrototype - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states._FunRandomEquipmentLoadoutStatePrototype.isStateReachable (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.HijackTransition - **INHERITS** -> gui.lobby_state_machine.transitions.GuardTransition (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.states.HijackTransition - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.HijackTransition.execute (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.states.HijackTransition - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.states.HijackTransition.getPriority (Runtime class dictionary)