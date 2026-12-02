# gui.impl.lobby.vehicle_hub

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.vehicle_hub
- **Objects:** 55
- **Updated:** 2026-12-02 11:14:05

## Objects

### gui.impl.lobby.vehicle_hub

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/vehicle_hub/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "ArmorState", 
    "GFNotificationTemplates", 
    "ModulesState", 
    "OverviewState", 
    "PerkAvailableNotification", 
    "R", 
    "StatsState", 
    "VehSkillTreeInitialState", 
    "VehSkillTreePrestigeState", 
    "VehSkillTreeProgressionState", 
    "VehSkillTreeState", 
    "VehicleHubCtx", 
    "absolute_import", 
    "camera_mover", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "registerGamefaceNotifications", 
    "sound_constants", 
    "states", 
    "sub_presenters", 
    "vehicle_hub_characteristics_presenter", 
    "vehicle_hub_main_view", 
    "vehicle_hub_wallet_presenter"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.ArmorState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "TAB_NAME", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_SUBHANGAR_GROUPS_BY_TANK_SIZE", 
    "_showVideo", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehicleHubChildState"
  ]
}

**Additional Topics:** Armor and Protection, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.ArmorState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.ArmorState"
}

**Additional Topics:** Armor and Protection, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.ArmorState._showVideo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.ArmorState"
}

**Additional Topics:** Armor and Protection, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.ArmorState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.ArmorState"
}

**Additional Topics:** Armor and Protection, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.GFNotificationTemplates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CHALLENGES_CHALLENGE_COMPLETED_NOTIFICATION", 
    "CHALLENGES_FAIL_NOTIFICATION", 
    "CHALLENGES_MISSION_COMPLETED_NOTIFICATION", 
    "CHALLENGES_SHIELD_USED_NOTIFICATION", 
    "CHALLENGES_START_NOTIFICATION", 
    "FREE_XP_VEHICLE_OBTAINED_NOTIFICATION", 
    "SENIORITY_AWARD_MANUAL_CLAIM_NOTIFICATION", 
    "SENIORITY_AWARD_TOKENS_NOTIFICATION", 
    "SENIORITY_AWARD_VEHICLE_SELECTION_NOTIFICATION", 
    "SKILL_TREE_PERK_AVAILABLE_NOTIFICATION", 
    "TEST_GF_NOTIFICATION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### gui.impl.lobby.vehicle_hub.ModulesState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "TAB_NAME", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_SUBHANGAR_GROUPS_BY_TANK_SIZE", 
    "_onEntered", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehicleHubChildState"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.ModulesState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.ModulesState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.ModulesState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.ModulesState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.ModulesState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.ModulesState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.OverviewState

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

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.OverviewState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.OverviewState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.PerkAvailableNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_PerkAvailableNotification__isButtonDisabled", 
    "_PerkAvailableNotification__itemsCache", 
    "_PerkAvailableNotification__onClose", 
    "_PerkAvailableNotification__onGoToProgression", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_update", 
    "onPrbEntitySwitched", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerStateChanged", 
    "viewModel"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener", 
    "gui.impl.lobby.gf_notifications.notification_base.NotificationBase"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Social Features and Communication, Vehicles

### gui.impl.lobby.vehicle_hub.PerkAvailableNotification._PerkAvailableNotification__isButtonDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.PerkAvailableNotification"
}

**Additional Topics:** Crew and Skills, User Interface, Social Features and Communication, Vehicles

### gui.impl.lobby.vehicle_hub.PerkAvailableNotification._PerkAvailableNotification__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.PerkAvailableNotification"
}

**Additional Topics:** Crew and Skills, User Interface, Social Features and Communication, Vehicles

### gui.impl.lobby.vehicle_hub.PerkAvailableNotification._PerkAvailableNotification__onGoToProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.PerkAvailableNotification"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.vehicle_hub.PerkAvailableNotification._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.PerkAvailableNotification"
}

**Additional Topics:** Crew and Skills, User Interface, Social Features and Communication, Vehicles

### gui.impl.lobby.vehicle_hub.PerkAvailableNotification._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.PerkAvailableNotification"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Social Features and Communication

### gui.impl.lobby.vehicle_hub.PerkAvailableNotification._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.PerkAvailableNotification"
}

**Additional Topics:** Crew and Skills, User Interface, Social Features and Communication, Vehicles

### gui.impl.lobby.vehicle_hub.PerkAvailableNotification._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.PerkAvailableNotification"
}

**Additional Topics:** Crew and Skills, User Interface, Social Features and Communication, Vehicles

### gui.impl.lobby.vehicle_hub.PerkAvailableNotification.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.PerkAvailableNotification"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.impl.lobby.vehicle_hub.PerkAvailableNotification.onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.PerkAvailableNotification"
}

**Additional Topics:** Crew and Skills, User Interface, Social Features and Communication, Vehicles

### gui.impl.lobby.vehicle_hub.PerkAvailableNotification.onUnitPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.PerkAvailableNotification"
}

**Additional Topics:** Crew and Skills, User Interface, Social Features and Communication, Vehicles

### gui.impl.lobby.vehicle_hub.PerkAvailableNotification.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.PerkAvailableNotification"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Crew and Skills, Social Features and Communication

### gui.impl.lobby.vehicle_hub.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.StatsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "STATE_ID", 
    "TAB_NAME", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_SUBHANGAR_GROUPS_BY_TANK_SIZE", 
    "_onEntered", 
    "_onExited"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehicleHubChildState"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.StatsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.StatsState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.StatsState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.StatsState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.StatsState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.StatsState"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.VehSkillTreeInitialState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_VehSkillTreeInitialState__itemsCache", 
    "_onEntered"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehSkillTreeSubStateBase"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.VehSkillTreeInitialState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.VehSkillTreeInitialState"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.VehSkillTreeInitialState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.VehSkillTreeInitialState"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.VehSkillTreePrestigeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "SUB_TAB_NAME", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehSkillTreeSubStateBase"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.VehSkillTreePrestigeState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.VehSkillTreePrestigeState"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.VehSkillTreePrestigeState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.VehSkillTreePrestigeState"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.VehSkillTreeProgressionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "SUB_TAB_NAME", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehSkillTreeSubStateBase"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.VehSkillTreeProgressionState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.VehSkillTreeProgressionState"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.VehSkillTreeProgressionState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.VehSkillTreeProgressionState"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.VehSkillTreeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "TAB_NAME", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_SUBHANGAR_GROUPS_BY_TANK_SIZE", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.states._VehicleHubChildState"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.VehSkillTreeState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.VehSkillTreeState"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.VehSkillTreeState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.VehSkillTreeState"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.VehSkillTreeState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.VehSkillTreeState"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.VehicleHubCtx

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

VehicleHubCtx(intCD, vehicleStrCD, style, outfit)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "intCD", 
    "outfit", 
    "style", 
    "vehicleStrCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.VehicleHubCtx._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.VehicleHubCtx"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.VehicleHubCtx._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VehicleHubCtx object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.VehicleHubCtx"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.VehicleHubCtx._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VehicleHubCtx object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.VehicleHubCtx"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.VehicleHubCtx.intCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.VehicleHubCtx"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.VehicleHubCtx.outfit

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.VehicleHubCtx"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.VehicleHubCtx.style

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.VehicleHubCtx"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.VehicleHubCtx.vehicleStrCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.VehicleHubCtx"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Vehicles

### gui.impl.lobby.vehicle_hub.getStateMachineRegistrators

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_hub.registerGamefaceNotifications

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gamefaceNotifications)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

## Relationships

- gui.impl.lobby.vehicle_hub.VehSkillTreePrestigeState - **INHERITS** -> gui.impl.lobby.vehicle_hub.states._VehSkillTreeSubStateBase (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.VehSkillTreePrestigeState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.VehSkillTreePrestigeState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.VehSkillTreePrestigeState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.VehSkillTreePrestigeState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.VehSkillTreeProgressionState - **INHERITS** -> gui.impl.lobby.vehicle_hub.states._VehSkillTreeSubStateBase (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.VehSkillTreeProgressionState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.VehSkillTreeProgressionState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.VehSkillTreeProgressionState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.VehSkillTreeProgressionState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.VehSkillTreeInitialState - **INHERITS** -> gui.impl.lobby.vehicle_hub.states._VehSkillTreeSubStateBase (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.VehSkillTreeInitialState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.VehSkillTreeInitialState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.VehSkillTreeInitialState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.VehSkillTreeInitialState._onEntered (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub - **IMPORTS** -> gui.impl.lobby.vehicle_hub.states (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.OverviewState - **INHERITS** -> gui.impl.lobby.vehicle_hub.states._VehicleHubChildState (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.OverviewState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.OverviewState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.ArmorState - **INHERITS** -> gui.impl.lobby.vehicle_hub.states._VehicleHubChildState (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.ArmorState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.ArmorState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.ArmorState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.ArmorState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.ArmorState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.ArmorState._showVideo (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.ModulesState - **INHERITS** -> gui.impl.lobby.vehicle_hub.states._VehicleHubChildState (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.ModulesState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.ModulesState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.ModulesState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.ModulesState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.ModulesState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.ModulesState._onEntered (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.VehSkillTreeState - **INHERITS** -> gui.impl.lobby.vehicle_hub.states._VehicleHubChildState (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.VehSkillTreeState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.VehSkillTreeState.registerStates (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.VehSkillTreeState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.VehSkillTreeState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.VehSkillTreeState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.VehSkillTreeState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.GFNotificationTemplates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub - **IMPORTS** -> gui.impl.lobby.vehicle_hub.sub_presenters (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.VehicleHubCtx - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.VehicleHubCtx - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.VehicleHubCtx._make (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.VehicleHubCtx - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.VehicleHubCtx.outfit (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.VehicleHubCtx - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.VehicleHubCtx._replace (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.VehicleHubCtx - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.VehicleHubCtx._asdict (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.VehicleHubCtx - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.VehicleHubCtx.style (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.VehicleHubCtx - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.VehicleHubCtx.intCD (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.VehicleHubCtx - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.VehicleHubCtx.vehicleStrCD (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.PerkAvailableNotification - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.PerkAvailableNotification - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.PerkAvailableNotification - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.PerkAvailableNotification.onUnitPlayerRemoved (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.PerkAvailableNotification - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.PerkAvailableNotification._PerkAvailableNotification__onGoToProgression (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.PerkAvailableNotification - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.PerkAvailableNotification._finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.PerkAvailableNotification - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.PerkAvailableNotification._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.PerkAvailableNotification - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.PerkAvailableNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.PerkAvailableNotification - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.PerkAvailableNotification._update (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.PerkAvailableNotification - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.PerkAvailableNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.PerkAvailableNotification - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.PerkAvailableNotification._PerkAvailableNotification__isButtonDisabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.PerkAvailableNotification - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.PerkAvailableNotification.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.PerkAvailableNotification - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.PerkAvailableNotification.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.PerkAvailableNotification - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.PerkAvailableNotification._PerkAvailableNotification__onClose (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub - **IMPORTS** -> gui.impl.lobby.vehicle_hub.sound_constants (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub - **IMPORTS** -> gui.impl.lobby.vehicle_hub.camera_mover (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.StatsState - **INHERITS** -> gui.impl.lobby.vehicle_hub.states._VehicleHubChildState (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.StatsState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.StatsState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.StatsState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.StatsState._onExited (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.StatsState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.StatsState._onEntered (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub - **IMPORTS** -> gui.impl.lobby.vehicle_hub.vehicle_hub_main_view (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub - **IMPORTS** -> gui.impl.lobby.vehicle_hub.vehicle_hub_wallet_presenter (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub - **IMPORTS** -> gui.impl.lobby.vehicle_hub.vehicle_hub_characteristics_presenter (Runtime module namespace reference)