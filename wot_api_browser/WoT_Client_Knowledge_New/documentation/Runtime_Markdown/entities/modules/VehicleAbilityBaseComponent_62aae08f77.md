# VehicleAbilityBaseComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/VehicleAbilityBaseComponent
- **Objects:** 31
- **Updated:** 2026-12-02 10:57:08

## Objects

### VehicleAbilityBaseComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/VehicleAbilityBaseComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "EventsSubscriber", 
    "FEEDBACK_EVENT_ID", 
    "VehicleAbilityBaseComponent", 
    "absolute_import", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleAbilityBaseComponent.EventsSubscriber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "addCallbackOnUnsubscribe", 
    "subscribeToContextEvent", 
    "subscribeToEvent", 
    "unsubscribeFromAllEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Vehicles

### VehicleAbilityBaseComponent.EventsSubscriber.addCallbackOnUnsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleAbilityBaseComponent.EventsSubscriber"
}

**Additional Topics:** Events and Handlers

### VehicleAbilityBaseComponent.EventsSubscriber.subscribeToContextEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, delegate, *contextIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleAbilityBaseComponent.EventsSubscriber"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Localization and Text

### VehicleAbilityBaseComponent.EventsSubscriber.subscribeToEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, delegate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleAbilityBaseComponent.EventsSubscriber"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Vehicles

### VehicleAbilityBaseComponent.EventsSubscriber.unsubscribeFromAllEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleAbilityBaseComponent.EventsSubscriber"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Vehicles

### VehicleAbilityBaseComponent.FEEDBACK_EVENT_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 88, 
  "attribute_names": [
    "DAMAGE_LOG_SUMMARY", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "ENEMY_DAMAGED_DEVICE_PLAYER", 
    "ENEMY_DAMAGED_HP_PLAYER", 
    "ENEMY_SECTOR_CAPTURED", 
    "ENTITY_IN_FOCUS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_VEHICLE_DAMAGES_DEVICES", 
    "ILLUMINATION_FLARE_SPOTTED_MARKER", 
    "INSPIRE_ASSIST", 
    "LS_GAMEPLAY_ACTION", 
    "LS_NO_HIT", 
    "MINIMAP_MARK_BASE", 
    "MINIMAP_MARK_CELL", 
    "MINIMAP_MARK_OBJECTIVE", 
    "MINIMAP_MARK_POSITION", 
    "MINIMAP_SHOW_MARKER", 
    "PLAYER_ASSIST_TO_KILL_ENEMY", 
    "PLAYER_ASSIST_TO_STUN_ENEMY", 
    "PLAYER_BLOCKED_CAPTURE", 
    "PLAYER_CAPTURED_BASE", 
    "PLAYER_DAMAGED_DEVICE_ENEMY", 
    "PLAYER_DAMAGED_HP_ENEMY", 
    "PLAYER_DROPPED_CAPTURE", 
    "PLAYER_KILLED_ENEMY", 
    "PLAYER_SPOTTED_ENEMY", 
    "PLAYER_STUN_ENEMIES", 
    "PLAYER_USED_ARMOR", 
    "POSTMORTEM_SUMMARY", 
    "SHOW_VEHICLE_DAMAGES_DEVICES", 
    "SMOKE_ASSIST", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "VEHICLE_ACTIVE_GUN_CHANGED", 
    "VEHICLE_AGGRESSIVE_DETECTION", 
    "VEHICLE_ALLY_SUPPORT", 
    "VEHICLE_AOE_HEAL", 
    "VEHICLE_AOE_INSPIRE", 
    "VEHICLE_ARMOR_MISSED", 
    "VEHICLE_ARMOR_PIERCED", 
    "VEHICLE_ARMOR_SCREEN_BLOCKED", 
    "VEHICLE_ATTRS_CHANGED", 
    "VEHICLE_BERSERK", 
    "VEHICLE_CONCENTRATION", 
    "VEHICLE_CRITICAL_HIT", 
    "VEHICLE_CRITICAL_HIT_CHASSIS", 
    "VEHICLE_CRITICAL_HIT_CHASSIS_PIERCED", 
    "VEHICLE_CUSTOM_MARKER", 
    "VEHICLE_DEAD", 
    "VEHICLE_DEBUFF", 
    "VEHICLE_DETECTED", 
    "VEHICLE_FAST_RECHARGE", 
    "VEHICLE_FRONTLINE_REGENERATION_KIT_ACTIVE", 
    "VEHICLE_FRONTLINE_STEALTH_RADAR_ACTIVE", 
    "VEHICLE_HAS_AMMO", 
    "VEHICLE_HEALTH", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_HEAL_POINT", 
    "VEHICLE_HIT", 
    "VEHICLE_HUNTER", 
    "VEHICLE_INSPIRE", 
    "VEHICLE_JUGGERNAUT", 
    "VEHICLE_MARCH", 
    "VEHICLE_PASSIVE_ENGINEERING", 
    "VEHICLE_POINT_RECON", 
    "VEHICLE_RECOVERY_CANCELED", 
    "VEHICLE_RECOVERY_KEY_PRESSED", 
    "VEHICLE_RECOVERY_STATE_UPDATE", 
    "VEHICLE_RED_LINE", 
    "VEHICLE_REPAIR_POINT", 
    "VEHICLE_RICOCHET", 
    "VEHICLE_RISKY_ATTACK_BUFF", 
    "VEHICLE_RISKY_ATTACK_HEAL", 
    "VEHICLE_SHOW_MARKER", 
    "VEHICLE_SHOW_MESSAGE", 
    "VEHICLE_SIGHT_POINTER_SPOTTED", 
    "VEHICLE_SNIPER", 
    "VEHICLE_STUN", 
    "VEHICLE_SURE_SHOT", 
    "VEHICLE_TRACK_BLOCKED", 
    "VEHICLE_VISIBILITY_CHANGED", 
    "VEHICLE_WHEEL_BLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_VehicleAbilityBaseComponent__entityIDMatches", 
    "_VehicleAbilityBaseComponent__onCameraChanged", 
    "_VehicleAbilityBaseComponent__onSwitchingViewPoint", 
    "_VehicleAbilityBaseComponent__postponeCallProcessing", 
    "_VehicleAbilityBaseComponent__pushToPostponeCall", 
    "_canUpdateTimer", 
    "_destroy", 
    "_getDuration", 
    "_getEquipment", 
    "_getMarkerData", 
    "_getTimerData", 
    "_onAppearanceReady", 
    "_onAvatarReady", 
    "_onUpdateObservedVehicleData", 
    "_subscribeOnEvents", 
    "_unSubscribeFromAllEvents", 
    "_updateMarker", 
    "_updateTimer", 
    "_updateVisuals", 
    "getInfo", 
    "onDestroy", 
    "onLeaveWorld", 
    "set_finishTime"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__entityIDMatches

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Vehicles

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onCameraChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Vehicles

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onSwitchingViewPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__postponeCallProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__pushToPostponeCall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Vehicles

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._canUpdateTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling, Vehicles

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._getDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._getEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._getMarkerData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Vehicles

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._getTimerData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling, Vehicles

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._onUpdateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._subscribeOnEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Vehicles

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._unSubscribeFromAllEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Vehicles

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._updateMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Vehicles

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._updateTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling, Vehicles

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._updateVisuals

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent.getInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent.set_finishTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._unSubscribeFromAllEvents (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onCameraChanged (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__postponeCallProcessing (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._updateVisuals (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._canUpdateTimer (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._getMarkerData (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__entityIDMatches (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._getDuration (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleAbilityBaseComponent.VehicleAbilityBaseComponent.set_finishTime (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._getTimerData (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onSwitchingViewPoint (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._updateMarker (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._onAvatarReady (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._getEquipment (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleAbilityBaseComponent.VehicleAbilityBaseComponent.getInfo (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._onAppearanceReady (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__pushToPostponeCall (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleAbilityBaseComponent.VehicleAbilityBaseComponent.onDestroy (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._subscribeOnEvents (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleAbilityBaseComponent.VehicleAbilityBaseComponent.onLeaveWorld (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._destroy (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._onUpdateObservedVehicleData (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._updateTimer (Runtime class dictionary)
- VehicleAbilityBaseComponent.FEEDBACK_EVENT_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleAbilityBaseComponent - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- VehicleAbilityBaseComponent.EventsSubscriber - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleAbilityBaseComponent.EventsSubscriber - **DECLARES_METHOD** -> VehicleAbilityBaseComponent.EventsSubscriber.subscribeToContextEvent (Runtime class dictionary)
- VehicleAbilityBaseComponent.EventsSubscriber - **DECLARES_METHOD** -> VehicleAbilityBaseComponent.EventsSubscriber.subscribeToEvent (Runtime class dictionary)
- VehicleAbilityBaseComponent.EventsSubscriber - **DECLARES_METHOD** -> VehicleAbilityBaseComponent.EventsSubscriber.addCallbackOnUnsubscribe (Runtime class dictionary)
- VehicleAbilityBaseComponent.EventsSubscriber - **DECLARES_METHOD** -> VehicleAbilityBaseComponent.EventsSubscriber.unsubscribeFromAllEvents (Runtime class dictionary)
- VehicleAbilityBaseComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)