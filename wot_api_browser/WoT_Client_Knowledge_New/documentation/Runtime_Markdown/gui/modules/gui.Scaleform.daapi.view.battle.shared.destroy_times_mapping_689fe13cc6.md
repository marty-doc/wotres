# gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping
- **Objects:** 20
- **Updated:** 2026-12-02 11:00:46

## Objects

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/destroy_times_mapping.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BATTLE_NOTIFICATIONS_TIMER_TYPES", 
    "DEATH_ZONES", 
    "FrontendMapping", 
    "LOG_ERROR", 
    "SoundGroups", 
    "VEHICLE_MISC_STATUS", 
    "_TIMER_STATES", 
    "absolute_import", 
    "getDefaultDeathZonesCodes", 
    "getDefaultDeathZonesTexts", 
    "getDefaultMiscStatuses", 
    "getTimerViewTypeID", 
    "listvalues", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.BATTLE_NOTIFICATIONS_TIMER_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "BERSERKER", 
    "CAPTURE_BLOCK", 
    "COMP7_AGGRESSIVE_DETECTION", 
    "COMP7_ALLY_SUPPORT", 
    "COMP7_AOE_HEAL", 
    "COMP7_AOE_INSPIRE", 
    "COMP7_ARTYLLERY_SUPPORT", 
    "COMP7_BERSERK", 
    "COMP7_CONCENTRATION", 
    "COMP7_FAST_RECHARGE", 
    "COMP7_HUNTER", 
    "COMP7_ILLUMINATION_FLARE", 
    "COMP7_JUGGERNAUT", 
    "COMP7_MARCH", 
    "COMP7_POINT_RECON", 
    "COMP7_RISKY_ATTACK", 
    "COMP7_RISKY_ATTACK_HEAL", 
    "COMP7_SNIPER", 
    "COMP7_SURE_SHOT", 
    "CORRODING_SHOT", 
    "CRITICAL_VIEW", 
    "DAMAGING_SMOKE", 
    "DAMAGING_ZONE", 
    "DANGER_ZONE", 
    "DEATH_ZONE", 
    "DROWN", 
    "EVENT_WARNING", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "GAS_ATTACK", 
    "HALF_OVERTURNED", 
    "HEALING", 
    "HEALING_CD", 
    "HP_RESTORE_ON_DAMAGE", 
    "INSPIRE", 
    "INSPIRE_CD", 
    "INSPIRE_INACTIVATION_SOURCE", 
    "INSPIRE_SOURCE", 
    "LOOT_PICKUP", 
    "MAP_DEATH_ZONE", 
    "ORANGE_ZONE", 
    "OVERTURNED", 
    "POI_BLOCKED_NOT_INVADER", 
    "POI_BLOCKED_NOT_USED_ABILITY", 
    "POI_BLOCKED_OVERTURNED", 
    "POI_CAPTURING", 
    "POI_CAPTURING_INTERRUPTED", 
    "POI_COOLDOWN", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIRING_CD", 
    "RESUPPLY", 
    "SECTOR_AIRSTRIKE", 
    "SHOT_PASSION", 
    "SMOKE", 
    "STEALTH_RADAR", 
    "STEALTH_RADAR_INACTIVE", 
    "STUN", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "THUNDER_STRIKE", 
    "UNDER_FIRE", 
    "WARNING_VIEW", 
    "WARNING_ZONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.DEATH_ZONES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "SECTOR_AIRSTRIKE", 
    "SECTOR_AIRSUPPORT", 
    "SECTOR_BOMBING", 
    "STATIC"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_FrontendMapping__deathZonesCodes", 
    "_FrontendMapping__deathZonesSounds", 
    "_FrontendMapping__loadDeathZoneSounds", 
    "_FrontendMapping__miscStatuses", 
    "clear", 
    "getDeathZoneTimersTypesIDs", 
    "getDestroyTimersTypesIDs", 
    "getSoundByDeathZone", 
    "getTimerTypeIDByDeathZoneCode", 
    "getTimerTypeIDByMiscCode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping._FrontendMapping__loadDeathZoneSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (soundsIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping"
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping"
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping.getDeathZoneTimersTypesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping"
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping.getDestroyTimersTypesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping"
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping.getSoundByDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping"
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping.getTimerTypeIDByDeathZoneCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping"
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping.getTimerTypeIDByMiscCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping"
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.VEHICLE_MISC_STATUS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "DESTROYED_DEVICE_IS_REPAIRING", 
    "DUALGUN_CHARGER_STATE", 
    "IN_DEATH_ZONE", 
    "IS_OBSERVED_BY_ENEMY", 
    "OTHER_VEHICLE_DAMAGED_DEVICES_VISIBLE", 
    "SIEGE_MODE_STATE_CHANGED", 
    "VEHICLE_DROWN_WARNING", 
    "VEHICLE_IS_OVERTURNED", 
    "_NOT_USED"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping._TIMER_STATES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "BERSERKER", 
    "CAPTURE_BLOCK", 
    "COMP7_AGGRESSIVE_DETECTION", 
    "COMP7_ALLY_SUPPORT", 
    "COMP7_AOE_HEAL", 
    "COMP7_AOE_INSPIRE", 
    "COMP7_ARTYLLERY_SUPPORT", 
    "COMP7_BERSERK", 
    "COMP7_CONCENTRATION", 
    "COMP7_FAST_RECHARGE", 
    "COMP7_HUNTER", 
    "COMP7_ILLUMINATION_FLARE", 
    "COMP7_JUGGERNAUT", 
    "COMP7_MARCH", 
    "COMP7_POINT_RECON", 
    "COMP7_RISKY_ATTACK", 
    "COMP7_RISKY_ATTACK_HEAL", 
    "COMP7_SNIPER", 
    "COMP7_SURE_SHOT", 
    "CORRODING_SHOT", 
    "CRITICAL_VIEW", 
    "DAMAGING_SMOKE", 
    "DAMAGING_ZONE", 
    "DANGER_ZONE", 
    "DEATH_ZONE", 
    "DROWN", 
    "EVENT_WARNING", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "GAS_ATTACK", 
    "HALF_OVERTURNED", 
    "HEALING", 
    "HEALING_CD", 
    "HP_RESTORE_ON_DAMAGE", 
    "INSPIRE", 
    "INSPIRE_CD", 
    "INSPIRE_INACTIVATION_SOURCE", 
    "INSPIRE_SOURCE", 
    "LOOT_PICKUP", 
    "MAP_DEATH_ZONE", 
    "ORANGE_ZONE", 
    "OVERTURNED", 
    "POI_BLOCKED_NOT_INVADER", 
    "POI_BLOCKED_NOT_USED_ABILITY", 
    "POI_BLOCKED_OVERTURNED", 
    "POI_CAPTURING", 
    "POI_CAPTURING_INTERRUPTED", 
    "POI_COOLDOWN", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIRING_CD", 
    "RESUPPLY", 
    "SECTOR_AIRSTRIKE", 
    "SHOT_PASSION", 
    "SMOKE", 
    "STEALTH_RADAR", 
    "STEALTH_RADAR_INACTIVE", 
    "STUN", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "THUNDER_STRIKE", 
    "UNDER_FIRE", 
    "WARNING_VIEW", 
    "WARNING_ZONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.getDefaultDeathZonesCodes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.getDefaultDeathZonesTexts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.getDefaultMiscStatuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.getTimerViewTypeID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (level)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping.getDestroyTimersTypesIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping.getDeathZoneTimersTypesIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping.getTimerTypeIDByDeathZoneCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping.getTimerTypeIDByMiscCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping._FrontendMapping__loadDeathZoneSounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping.getSoundByDeathZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.BATTLE_NOTIFICATIONS_TIMER_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping._TIMER_STATES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping - **IMPORTS** -> SoundGroups (Runtime module namespace reference)