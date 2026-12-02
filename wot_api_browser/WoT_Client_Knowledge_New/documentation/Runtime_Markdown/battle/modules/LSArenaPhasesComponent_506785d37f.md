# LSArenaPhasesComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/LSArenaPhasesComponent
- **Objects:** 59
- **Updated:** 2026-12-02 10:56:55

## Objects

### LSArenaPhasesComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSArenaPhasesComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BigWorld", 
    "CallbackDelayer", 
    "DynamicScriptComponent", 
    "EVENT_BUS_SCOPE", 
    "EffectsListPlayer", 
    "Event", 
    "GameEvent", 
    "INVALID_PHASE", 
    "LSArenaPhasesComponent", 
    "LSEffects", 
    "LSEnvironmentSwitcher", 
    "_logger", 
    "absolute_import", 
    "effectsFromSection", 
    "g_eventBus", 
    "getEffectSection", 
    "isPlayerAvatar", 
    "logging", 
    "newFakeModel"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.CallbackDelayer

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

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### LSArenaPhasesComponent.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### LSArenaPhasesComponent.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### LSArenaPhasesComponent.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### LSArenaPhasesComponent.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### LSArenaPhasesComponent.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### LSArenaPhasesComponent.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### LSArenaPhasesComponent.DynamicScriptComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaPhasesComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaPhasesComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaPhasesComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaPhasesComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.EVENT_BUS_SCOPE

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### LSArenaPhasesComponent.EffectsListPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_EffectsListPlayer__getKeyPointIdx", 
    "_EffectsListPlayer__isNeedToPlay", 
    "_EffectsListPlayer__playKeyPoint", 
    "activeEffects", 
    "clear", 
    "clearInProgress", 
    "effectsList", 
    "isPlaying", 
    "keyOff", 
    "play", 
    "reattachTo", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.EffectsListPlayer._EffectsListPlayer__isNeedToPlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, waitForKeyOff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.EffectsListPlayer._EffectsListPlayer__playKeyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.EffectsListPlayer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.EffectsListPlayer.effectsList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaPhasesComponent.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.EffectsListPlayer.isPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaPhasesComponent.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.EffectsListPlayer.keyOff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.EffectsListPlayer.play

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.EffectsListPlayer.reattachTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.EffectsListPlayer.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.GameEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ARENA_BORDER_TYPE_CHANGED", 
    "BATTLE_LOADING", 
    "CALLOUT_DISPLAY_EVENT", 
    "CHANGE_AMMUNITION_SETUP", 
    "CHANGE_APP_RESOLUTION", 
    "CHARGE_RELEASED", 
    "CHOICE_CONSUMABLE", 
    "COMMANDER_HINT", 
    "CONTROL_MODE_CHANGE", 
    "CROSSHAIR_VIEW", 
    "CROSSHAIR_VISIBILITY", 
    "DESTROY_TIMERS_PANEL", 
    "EVENT_STATS", 
    "FADE_OUT_AND_IN", 
    "FULL_STATS", 
    "FULL_STATS_PERSONAL_RESERVES", 
    "FULL_STATS_QUEST_PROGRESS", 
    "GO_TO_PREBATTLE_HIGHLIGHTS", 
    "GUI_VISIBILITY", 
    "GUN_MARKER_VISIBILITY", 
    "HIDE_BTN_HINT", 
    "HIDE_CURSOR", 
    "HIDE_EXTERNAL_COMPONENTS", 
    "HIDE_LOBBY_SUB_CONTAINER_ITEMS", 
    "HIDE_VEHICLE_UPGRADE", 
    "MARKERS_2D_VISIBILITY", 
    "MINIMAP_CMD", 
    "MINIMAP_VISIBLE_CMD", 
    "NEXT_PLAYERS_PANEL_MODE", 
    "ON_BACKGROUND_ALPHA_CHANGE", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "PLAYING_TIME_ON_ARENA", 
    "POINT_OF_INTEREST_ADDED", 
    "POINT_OF_INTEREST_REMOVED", 
    "PREBATTLE_INPUT_STATE_LOCKED", 
    "PRE_CHARGE", 
    "RADIAL_MENU_CMD", 
    "RESPOND_TO_CALLOUT", 
    "RETURN_FROM_PREBATTLE_HIGHLIGHTS", 
    "REVEAL_LOBBY_SUB_CONTAINER_ITEMS", 
    "ROLE_HINT_TOGGLE", 
    "SCREEN_SHOT_MADE", 
    "SHOW_BTN_HINT", 
    "SHOW_CURSOR", 
    "SHOW_EXTENDED_INFO", 
    "SHOW_EXTERNAL_COMPONENTS", 
    "SNIPER_CAMERA_TRANSITION", 
    "TOGGLE_DEBUG_PIERCING_PANEL", 
    "TOGGLE_GUI", 
    "TOGGLE_VOIP_CHANNEL_ENABLED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### LSArenaPhasesComponent.INVALID_PHASE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.LSArenaPhasesComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_onAvatarReady", 
    "_onBattleLoading", 
    "_setupEnvironment", 
    "cleanBCMarkers", 
    "getInstance", 
    "hideVehicleOnMinimap", 
    "isLastPhase", 
    "onCleanBCMarkersRequested", 
    "onDestroy", 
    "onHideVehicleOnMinimap", 
    "onPhaseChanged", 
    "onPhaseTimeChanged", 
    "set_activeEnvironment", 
    "set_activePhase", 
    "set_isBCMarkersCleanupEnabled", 
    "set_timeLeft"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.LSArenaPhasesComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.LSArenaPhasesComponent._onBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.LSArenaPhasesComponent._setupEnvironment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### LSArenaPhasesComponent.LSArenaPhasesComponent.cleanBCMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSArenaPhasesComponent.LSArenaPhasesComponent.getInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.LSArenaPhasesComponent.hideVehicleOnMinimap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSArenaPhasesComponent.LSArenaPhasesComponent.isLastPhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.LSArenaPhasesComponent.onCleanBCMarkersRequested

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.LSArenaPhasesComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.LSArenaPhasesComponent.onHideVehicleOnMinimap

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSArenaPhasesComponent.LSArenaPhasesComponent.onPhaseChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.LSArenaPhasesComponent.onPhaseTimeChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.LSArenaPhasesComponent.set_activeEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### LSArenaPhasesComponent.LSArenaPhasesComponent.set_activePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### LSArenaPhasesComponent.LSArenaPhasesComponent.set_timeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.LSEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "PHASE_SWITCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.LSEnvironmentSwitcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_cancelOngoingSwitcher", 
    "_switchEnvironment", 
    "onDestroy", 
    "setupEnvironment"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### LSArenaPhasesComponent.LSEnvironmentSwitcher._cancelOngoingSwitcher

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.LSEnvironmentSwitcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### LSArenaPhasesComponent.LSEnvironmentSwitcher._switchEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, envName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.LSEnvironmentSwitcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### LSArenaPhasesComponent.LSEnvironmentSwitcher.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.LSEnvironmentSwitcher"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.LSEnvironmentSwitcher.setupEnvironment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaPhasesComponent.LSEnvironmentSwitcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### LSArenaPhasesComponent._logger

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### LSArenaPhasesComponent.effectsFromSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.getEffectSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.isPlayerAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSArenaPhasesComponent.newFakeModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- LSArenaPhasesComponent.GameEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- LSArenaPhasesComponent - **IMPORTS** -> logging (Runtime module namespace reference)
- LSArenaPhasesComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSArenaPhasesComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSArenaPhasesComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSArenaPhasesComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSArenaPhasesComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSArenaPhasesComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSArenaPhasesComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSArenaPhasesComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSArenaPhasesComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSArenaPhasesComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSArenaPhasesComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSArenaPhasesComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSArenaPhasesComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSArenaPhasesComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSArenaPhasesComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSArenaPhasesComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSArenaPhasesComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSArenaPhasesComponent.LSArenaPhasesComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSArenaPhasesComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaPhasesComponent.LSArenaPhasesComponent.cleanBCMarkers (Runtime class dictionary)
- LSArenaPhasesComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaPhasesComponent.LSArenaPhasesComponent.onPhaseTimeChanged (Runtime class dictionary)
- LSArenaPhasesComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaPhasesComponent.LSArenaPhasesComponent.set_activeEnvironment (Runtime class dictionary)
- LSArenaPhasesComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaPhasesComponent.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled (Runtime class dictionary)
- LSArenaPhasesComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaPhasesComponent.LSArenaPhasesComponent.onCleanBCMarkersRequested (Runtime class dictionary)
- LSArenaPhasesComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaPhasesComponent.LSArenaPhasesComponent.onHideVehicleOnMinimap (Runtime class dictionary)
- LSArenaPhasesComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaPhasesComponent.LSArenaPhasesComponent._onAvatarReady (Runtime class dictionary)
- LSArenaPhasesComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaPhasesComponent.LSArenaPhasesComponent.onPhaseChanged (Runtime class dictionary)
- LSArenaPhasesComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaPhasesComponent.LSArenaPhasesComponent._setupEnvironment (Runtime class dictionary)
- LSArenaPhasesComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaPhasesComponent.LSArenaPhasesComponent.set_activePhase (Runtime class dictionary)
- LSArenaPhasesComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaPhasesComponent.LSArenaPhasesComponent.getInstance (Runtime class dictionary)
- LSArenaPhasesComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaPhasesComponent.LSArenaPhasesComponent.onDestroy (Runtime class dictionary)
- LSArenaPhasesComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaPhasesComponent.LSArenaPhasesComponent._onBattleLoading (Runtime class dictionary)
- LSArenaPhasesComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaPhasesComponent.LSArenaPhasesComponent.set_timeLeft (Runtime class dictionary)
- LSArenaPhasesComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaPhasesComponent.LSArenaPhasesComponent.hideVehicleOnMinimap (Runtime class dictionary)
- LSArenaPhasesComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaPhasesComponent.LSArenaPhasesComponent.isLastPhase (Runtime class dictionary)
- LSArenaPhasesComponent.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSArenaPhasesComponent.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- LSArenaPhasesComponent.CallbackDelayer - **DECLARES_METHOD** -> LSArenaPhasesComponent.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- LSArenaPhasesComponent.CallbackDelayer - **DECLARES_METHOD** -> LSArenaPhasesComponent.CallbackDelayer.delayCallback (Runtime class dictionary)
- LSArenaPhasesComponent.CallbackDelayer - **DECLARES_METHOD** -> LSArenaPhasesComponent.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- LSArenaPhasesComponent.CallbackDelayer - **DECLARES_METHOD** -> LSArenaPhasesComponent.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- LSArenaPhasesComponent.CallbackDelayer - **DECLARES_METHOD** -> LSArenaPhasesComponent.CallbackDelayer.destroy (Runtime class dictionary)
- LSArenaPhasesComponent.CallbackDelayer - **DECLARES_METHOD** -> LSArenaPhasesComponent.CallbackDelayer.stopCallback (Runtime class dictionary)
- LSArenaPhasesComponent.LSEnvironmentSwitcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSArenaPhasesComponent.LSEnvironmentSwitcher - **DECLARES_METHOD** -> LSArenaPhasesComponent.LSEnvironmentSwitcher._cancelOngoingSwitcher (Runtime class dictionary)
- LSArenaPhasesComponent.LSEnvironmentSwitcher - **DECLARES_METHOD** -> LSArenaPhasesComponent.LSEnvironmentSwitcher.setupEnvironment (Runtime class dictionary)
- LSArenaPhasesComponent.LSEnvironmentSwitcher - **DECLARES_METHOD** -> LSArenaPhasesComponent.LSEnvironmentSwitcher._switchEnvironment (Runtime class dictionary)
- LSArenaPhasesComponent.LSEnvironmentSwitcher - **DECLARES_METHOD** -> LSArenaPhasesComponent.LSEnvironmentSwitcher.onDestroy (Runtime class dictionary)
- LSArenaPhasesComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- LSArenaPhasesComponent - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- LSArenaPhasesComponent.EffectsListPlayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSArenaPhasesComponent.EffectsListPlayer - **DECLARES_METHOD** -> LSArenaPhasesComponent.EffectsListPlayer.reattachTo (Runtime class dictionary)
- LSArenaPhasesComponent.EffectsListPlayer - **DECLARES_METHOD** -> LSArenaPhasesComponent.EffectsListPlayer.play (Runtime class dictionary)
- LSArenaPhasesComponent.EffectsListPlayer - **DECLARES_METHOD** -> LSArenaPhasesComponent.EffectsListPlayer.clear (Runtime class dictionary)
- LSArenaPhasesComponent.EffectsListPlayer - **DECLARES_METHOD** -> LSArenaPhasesComponent.EffectsListPlayer.stop (Runtime class dictionary)
- LSArenaPhasesComponent.EffectsListPlayer - **DECLARES_PROPERTY** -> LSArenaPhasesComponent.EffectsListPlayer.effectsList (Runtime property descriptor)
- LSArenaPhasesComponent.EffectsListPlayer - **DECLARES_METHOD** -> LSArenaPhasesComponent.EffectsListPlayer._EffectsListPlayer__isNeedToPlay (Runtime class dictionary)
- LSArenaPhasesComponent.EffectsListPlayer - **DECLARES_METHOD** -> LSArenaPhasesComponent.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx (Runtime class dictionary)
- LSArenaPhasesComponent.EffectsListPlayer - **DECLARES_METHOD** -> LSArenaPhasesComponent.EffectsListPlayer._EffectsListPlayer__playKeyPoint (Runtime class dictionary)
- LSArenaPhasesComponent.EffectsListPlayer - **DECLARES_METHOD** -> LSArenaPhasesComponent.EffectsListPlayer.keyOff (Runtime class dictionary)
- LSArenaPhasesComponent.EffectsListPlayer - **DECLARES_PROPERTY** -> LSArenaPhasesComponent.EffectsListPlayer.isPlaying (Runtime property descriptor)
- LSArenaPhasesComponent - **IMPORTS** -> Event (Runtime module namespace reference)
- LSArenaPhasesComponent.LSEffects - **INHERITS** -> __builtin__.object (Runtime class __bases__)