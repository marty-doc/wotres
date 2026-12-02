# VehicleSelfBuffComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/VehicleSelfBuffComponent
- **Objects:** 31
- **Updated:** 2026-12-02 10:57:10

## Objects

### VehicleSelfBuffComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/VehicleSelfBuffComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BATTLE_MARKER_STATES", 
    "BattleRoyaleEquipments", 
    "BigWorld", 
    "VEHICLE_VIEW_STATE", 
    "VehicleAbilityBaseComponent", 
    "VehicleSelfBuffComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleSelfBuffComponent.BATTLE_MARKER_STATES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE_STATE", 
    "BERSERKER_STATE", 
    "COMP7_AGGRESSIVE_DETECTION_STATE", 
    "COMP7_ALLY_SUPPORT_STATE", 
    "COMP7_AOE_HEAL_STATE", 
    "COMP7_AOE_INSPIRE_STATE", 
    "COMP7_ARTYLLERY_SUPPORT_STATE", 
    "COMP7_BERSERK_STATE", 
    "COMP7_CONCENTRATION_STATE", 
    "COMP7_FAST_RECHARGE_STATE", 
    "COMP7_HUNTER_STATE", 
    "COMP7_ILLUMINATION_FLARE_MARKER", 
    "COMP7_JUGGERNAUT_STATE", 
    "COMP7_MARCH_STATE", 
    "COMP7_POINT_RECON_STATE", 
    "COMP7_RISKY_ATTACK_HEAL_STATE", 
    "COMP7_RISKY_ATTACK_STATE", 
    "COMP7_SNIPER_STATE", 
    "COMP7_SURE_SHOT_STATE", 
    "CONFIRMED_STATE", 
    "DEBUFF_STATE", 
    "ENGINEER_STATE", 
    "FIRE_CIRCLE_STATE", 
    "FL_REGENERATION_KIT_STATE", 
    "HEALING_STATE", 
    "INSPIRED_STATE", 
    "INSPIRING_STATE", 
    "REPAIRING_STATE", 
    "SHOT_PASSION_STATE", 
    "STEALTH_STATE", 
    "STUN_STATE", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "THUNDER_STRIKE_STATE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### VehicleSelfBuffComponent.BattleRoyaleEquipments

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AFTER_BURNING", 
    "ARCADE_SMOKE", 
    "BERSERKER", 
    "BOMBER", 
    "CLING_BRANDER", 
    "CORRODING_SHOT", 
    "FIRE_CIRCLE", 
    "HEAL_POINT", 
    "KAMIKAZE", 
    "LARGE_REPAIRKIT", 
    "MINE_FIELD", 
    "REGENERATION_KIT", 
    "REPAIR_POINT", 
    "SELF_BUFF", 
    "SHOT_PASSION", 
    "SMOKE", 
    "SMOKE_WITH_DAMAGE", 
    "THUNDER_STRIKE", 
    "TRAP_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### VehicleSelfBuffComponent.VEHICLE_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent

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

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__entityIDMatches

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Vehicles

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onCameraChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Vehicles

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onSwitchingViewPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__postponeCallProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__pushToPostponeCall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Vehicles

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._canUpdateTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling, Vehicles

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._getDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._getEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._getMarkerData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Vehicles

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._getTimerData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling, Vehicles

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._onUpdateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._subscribeOnEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Vehicles

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._unSubscribeFromAllEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Vehicles

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._updateMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Vehicles

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._updateTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling, Vehicles

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._updateVisuals

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent.getInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent.set_finishTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleSelfBuffComponent.VehicleSelfBuffComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "EQUIPMENT_NAME", 
    "_VehicleSelfBuffComponent__MARKER_ID", 
    "_VehicleSelfBuffComponent__TIMER_VIEW_ID", 
    "_getDuration", 
    "_updateTimer"
  ], 
  "bases": [
    "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleSelfBuffComponent.VehicleSelfBuffComponent._getDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSelfBuffComponent.VehicleSelfBuffComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleSelfBuffComponent.VehicleSelfBuffComponent._updateTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleSelfBuffComponent.VehicleSelfBuffComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling, Vehicles

## Relationships

- VehicleSelfBuffComponent.BattleRoyaleEquipments - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleSelfBuffComponent.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleSelfBuffComponent.VehicleSelfBuffComponent - **INHERITS** -> VehicleAbilityBaseComponent.VehicleAbilityBaseComponent (Runtime class __bases__)
- VehicleSelfBuffComponent.VehicleSelfBuffComponent - **DECLARES_METHOD** -> VehicleSelfBuffComponent.VehicleSelfBuffComponent._getDuration (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleSelfBuffComponent - **DECLARES_METHOD** -> VehicleSelfBuffComponent.VehicleSelfBuffComponent._updateTimer (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleSelfBuffComponent.VehicleAbilityBaseComponent._unSubscribeFromAllEvents (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleSelfBuffComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onCameraChanged (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleSelfBuffComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__postponeCallProcessing (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleSelfBuffComponent.VehicleAbilityBaseComponent._updateVisuals (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleSelfBuffComponent.VehicleAbilityBaseComponent._canUpdateTimer (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleSelfBuffComponent.VehicleAbilityBaseComponent._getMarkerData (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleSelfBuffComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__entityIDMatches (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleSelfBuffComponent.VehicleAbilityBaseComponent._getDuration (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleSelfBuffComponent.VehicleAbilityBaseComponent.set_finishTime (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleSelfBuffComponent.VehicleAbilityBaseComponent._getTimerData (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleSelfBuffComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onSwitchingViewPoint (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleSelfBuffComponent.VehicleAbilityBaseComponent._updateMarker (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleSelfBuffComponent.VehicleAbilityBaseComponent._onAvatarReady (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleSelfBuffComponent.VehicleAbilityBaseComponent._getEquipment (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleSelfBuffComponent.VehicleAbilityBaseComponent.getInfo (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleSelfBuffComponent.VehicleAbilityBaseComponent._onAppearanceReady (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleSelfBuffComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__pushToPostponeCall (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleSelfBuffComponent.VehicleAbilityBaseComponent.onDestroy (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleSelfBuffComponent.VehicleAbilityBaseComponent._subscribeOnEvents (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleSelfBuffComponent.VehicleAbilityBaseComponent.onLeaveWorld (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleSelfBuffComponent.VehicleAbilityBaseComponent._destroy (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleSelfBuffComponent.VehicleAbilityBaseComponent._onUpdateObservedVehicleData (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleSelfBuffComponent.VehicleAbilityBaseComponent._updateTimer (Runtime class dictionary)
- VehicleSelfBuffComponent.BATTLE_MARKER_STATES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleSelfBuffComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)