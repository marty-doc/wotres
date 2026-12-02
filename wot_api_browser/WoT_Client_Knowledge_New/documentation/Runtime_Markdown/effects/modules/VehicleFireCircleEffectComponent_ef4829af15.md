# VehicleFireCircleEffectComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Visual Effects
- **Identifier:** REPL://module/VehicleFireCircleEffectComponent
- **Objects:** 34
- **Updated:** 2026-12-02 10:57:09

## Objects

### VehicleFireCircleEffectComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/VehicleFireCircleEffectComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BATTLE_MARKER_STATES", 
    "BattleRoyaleEquipments", 
    "TYPE_CHECKING", 
    "VEHICLE_VIEW_STATE", 
    "VehicleAbilityBaseComponent", 
    "VehicleFireCircleEffectComponent", 
    "absolute_import", 
    "first", 
    "vehicles"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### VehicleFireCircleEffectComponent.BATTLE_MARKER_STATES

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### VehicleFireCircleEffectComponent.BattleRoyaleEquipments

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

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, User Interface

### VehicleFireCircleEffectComponent.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### VehicleFireCircleEffectComponent.VEHICLE_VIEW_STATE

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

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__entityIDMatches

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onCameraChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onSwitchingViewPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__postponeCallProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__pushToPostponeCall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._canUpdateTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._getDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._getEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Vehicles

### VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._getMarkerData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._getTimerData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._onUpdateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._subscribeOnEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._unSubscribeFromAllEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._updateMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._updateTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._updateVisuals

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent.getInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent.set_finishTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### VehicleFireCircleEffectComponent.VehicleFireCircleEffectComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_VehicleFireCircleEffectComponent__CLASS_NAME", 
    "_VehicleFireCircleEffectComponent__MARKER_ID", 
    "_VehicleFireCircleEffectComponent__TIMER_VIEW_ID", 
    "_destroy", 
    "_getDuration", 
    "getEquipment"
  ], 
  "bases": [
    "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### VehicleFireCircleEffectComponent.VehicleFireCircleEffectComponent._destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFireCircleEffectComponent.VehicleFireCircleEffectComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### VehicleFireCircleEffectComponent.VehicleFireCircleEffectComponent._getDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFireCircleEffectComponent.VehicleFireCircleEffectComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### VehicleFireCircleEffectComponent.VehicleFireCircleEffectComponent.getEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFireCircleEffectComponent.VehicleFireCircleEffectComponent"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Vehicles

### VehicleFireCircleEffectComponent.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

## Relationships

- VehicleFireCircleEffectComponent.BattleRoyaleEquipments - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleFireCircleEffectComponent.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleFireCircleEffectComponent - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- VehicleFireCircleEffectComponent.VehicleFireCircleEffectComponent - **INHERITS** -> VehicleAbilityBaseComponent.VehicleAbilityBaseComponent (Runtime class __bases__)
- VehicleFireCircleEffectComponent.VehicleFireCircleEffectComponent - **DECLARES_METHOD** -> VehicleFireCircleEffectComponent.VehicleFireCircleEffectComponent._getDuration (Runtime class dictionary)
- VehicleFireCircleEffectComponent.VehicleFireCircleEffectComponent - **DECLARES_METHOD** -> VehicleFireCircleEffectComponent.VehicleFireCircleEffectComponent._destroy (Runtime class dictionary)
- VehicleFireCircleEffectComponent.VehicleFireCircleEffectComponent - **DECLARES_METHOD** -> VehicleFireCircleEffectComponent.VehicleFireCircleEffectComponent.getEquipment (Runtime class dictionary)
- VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._unSubscribeFromAllEvents (Runtime class dictionary)
- VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onCameraChanged (Runtime class dictionary)
- VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__postponeCallProcessing (Runtime class dictionary)
- VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._updateVisuals (Runtime class dictionary)
- VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._canUpdateTimer (Runtime class dictionary)
- VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._getMarkerData (Runtime class dictionary)
- VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__entityIDMatches (Runtime class dictionary)
- VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._getDuration (Runtime class dictionary)
- VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent.set_finishTime (Runtime class dictionary)
- VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._getTimerData (Runtime class dictionary)
- VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onSwitchingViewPoint (Runtime class dictionary)
- VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._updateMarker (Runtime class dictionary)
- VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._onAvatarReady (Runtime class dictionary)
- VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._getEquipment (Runtime class dictionary)
- VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent.getInfo (Runtime class dictionary)
- VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._onAppearanceReady (Runtime class dictionary)
- VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__pushToPostponeCall (Runtime class dictionary)
- VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent.onDestroy (Runtime class dictionary)
- VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._subscribeOnEvents (Runtime class dictionary)
- VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent.onLeaveWorld (Runtime class dictionary)
- VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._destroy (Runtime class dictionary)
- VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._onUpdateObservedVehicleData (Runtime class dictionary)
- VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent - **DECLARES_METHOD** -> VehicleFireCircleEffectComponent.VehicleAbilityBaseComponent._updateTimer (Runtime class dictionary)
- VehicleFireCircleEffectComponent.BATTLE_MARKER_STATES - **INHERITS** -> __builtin__.object (Runtime class __bases__)