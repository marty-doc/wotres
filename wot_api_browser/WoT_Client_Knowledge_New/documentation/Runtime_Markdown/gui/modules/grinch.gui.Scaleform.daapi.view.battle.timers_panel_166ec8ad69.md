# grinch.gui.Scaleform.daapi.view.battle.timers_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/grinch.gui.Scaleform.daapi.view.battle.timers_panel
- **Objects:** 49
- **Updated:** 2026-12-02 11:00:18

## Objects

### grinch.gui.Scaleform.daapi.view.battle.timers_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/timers_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BATTLE_NOTIFICATIONS_TIMER_COLORS", 
    "BATTLE_NOTIFICATIONS_TIMER_LINKAGES", 
    "GrinchTimersPanel", 
    "R", 
    "TIMER_VIEW_STATE", 
    "TimersPanel", 
    "VEHICLE_VIEW_STATE", 
    "_CHASED_BY_MISSILE", 
    "_DART_STUN_UI_TIMER", 
    "_FLARE_MARK_UI_TIMER", 
    "_FREEZING_ZONE_UI_TIMER", 
    "_HEALING_INTERRUPTED", 
    "_TIMERS_PRIORITY", 
    "_TIMER_STATES", 
    "absolute_import", 
    "backport", 
    "grinch_battle_constants"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.BATTLE_NOTIFICATIONS_TIMER_COLORS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CUSTOM", 
    "GRAY", 
    "GREEN", 
    "GREEN_DISABLED", 
    "LIGHT_BLUE", 
    "ORANGE", 
    "ORANGE_WARNING", 
    "RED", 
    "WHITE", 
    "YELLOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.BATTLE_NOTIFICATIONS_TIMER_LINKAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 89, 
  "attribute_names": [
    "AIRSTRIKE_ICON", 
    "BATTLE_ROYALE_COUNTER_TIMER_UI", 
    "BATTLE_ROYALE_DESTROY_TIMER_UI", 
    "BATTLE_ROYALE_TIMER_UI", 
    "BERSERKER_ICON", 
    "BLOCKED_ICON", 
    "COMP7_AGGRESSIVE_DETECTION_ICON", 
    "COMP7_ALLY_SUPPORT_ICON", 
    "COMP7_AOE_HEAL_ICON", 
    "COMP7_AOE_INSPIRE_ICON", 
    "COMP7_BERSERK_ICON", 
    "COMP7_CONCENTRATION_ICON", 
    "COMP7_HUNTER_ICON", 
    "COMP7_ILLUMINATION_FLARE_ICON", 
    "COMP7_JUGGERNAUT_ICON", 
    "COMP7_MARCH_ICON", 
    "COMP7_RISKY_ATTACK_HEAL_ICON", 
    "COMP7_RISKY_ATTACK_ICON", 
    "COMP7_SNIPER_ICON", 
    "COMP7_SURE_SHOT_ICON", 
    "CORRODING_SHOT_ICON", 
    "DAMAGING_DEATHZONE_ICON", 
    "DAMAGING_DEATHZONE_ICON_CN", 
    "DAMAGING_SMOKE_ICON", 
    "DANGER_ICON", 
    "DEATHZONE_ICON", 
    "DEATHZONE_ICON_CN", 
    "DESTROY_TIMER_DANGER_ZONE", 
    "DESTROY_TIMER_DANGER_ZONE_SMALL", 
    "DESTROY_TIMER_UI", 
    "DROWN_ICON", 
    "ENEMY_SMOKE_ICON", 
    "EVENTWARNING_ICON", 
    "FIRE_CIRCLE_ICON", 
    "FIRE_ICON", 
    "GAS_DRAFT_ICON", 
    "GRINCH_DANGER_ICON", 
    "GRINCH_DART_STUN_MARK_ICON", 
    "GRINCH_FLARE_MARK_ICON", 
    "GRINCH_INTERRUPTED_HEALING_ICON", 
    "GRINCH_MISSILE_ICON", 
    "GRINCH_WARNING_ICON", 
    "HALF_OVERTURNED_ICON", 
    "HEAL_ICON_FRONTLINE", 
    "HEAL_POINT_ICON", 
    "HP_RESTORE_ON_DAMAGE_ICON", 
    "INSPIRE_ICON", 
    "INSPIRE_SOURCE_ICON", 
    "ORANGE_ZONE_ICON_CONTENT", 
    "OVERTURNED_GREEN_ICON", 
    "OVERTURNED_ICON", 
    "POI_GREEN_ARTILLERY_ICON", 
    "POI_GREEN_ARTILLERY_SMALL_ICON", 
    "POI_GREEN_ILLUMINATION_FLARE_ICON", 
    "POI_GREEN_ILLUMINATION_FLARE_SMALL_ICON", 
    "POI_GREEN_RECON_ICON", 
    "POI_GREEN_RECON_SMALL_ICON", 
    "POI_MAIN_TIMER_UI", 
    "POI_ORANGE_ARTILLERY_ICON", 
    "POI_ORANGE_ARTILLERY_SMALL_ICON", 
    "POI_ORANGE_CROSS_ICON", 
    "POI_ORANGE_CROSS_SMALL_ICON", 
    "POI_ORANGE_ILLUMINATION_FLARE_ICON", 
    "POI_ORANGE_ILLUMINATION_FLARE_SMALL_ICON", 
    "POI_ORANGE_RECON_ICON", 
    "POI_ORANGE_RECON_SMALL_ICON", 
    "POI_SECONDARY_TIMER_UI", 
    "POI_TIMER_UI", 
    "RECOVERY_ICON", 
    "RECOVERY_ICON_CONTENT", 
    "RECOVERY_ZONE_ICON", 
    "RESUPPLY_TIMER_SMALL_UI", 
    "RESUPPLY_TIMER_UI", 
    "SECONDARY_TIMER_UI", 
    "SHIELD_ICON", 
    "SHOT_PASSION_ICON", 
    "SMOKE_ICON", 
    "STATUS_NOTIFICATION_TIMER", 
    "STEALTH_ICON", 
    "STEALTH_INACTIVE_ICON", 
    "STUN_ICON", 
    "TARGET_DESIGNATOR_ICON", 
    "THUNDER_STRIKE_ICON", 
    "UNDER_FIRE_ICON", 
    "WARNING_ICON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.GrinchTimersPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_generateMainTimersData", 
    "_onVehicleStateUpdated"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.GrinchTimersPanel._generateMainTimersData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.GrinchTimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.GrinchTimersPanel._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.GrinchTimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.R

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

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TIMER_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CRITICAL", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "_TimersPanel__hasOverlappingMechanic", 
    "_TimersPanel__hideAll", 
    "_TimersPanel__initData", 
    "_TimersPanel__onCameraChanged", 
    "_TimersPanel__onCrosshairViewChanged", 
    "_TimersPanel__onVehicleControlling", 
    "_TimersPanel__playDeathZoneSound", 
    "_TimersPanel__playStunSoundIfNeed", 
    "_TimersPanel__setFireInVehicle", 
    "_TimersPanel__setVehicleInMapDeathZone", 
    "_TimersPanel__setVehicleInWaringZone", 
    "_TimersPanel__showCaptureBlockTimer", 
    "_TimersPanel__showStunTimer", 
    "_TimersPanel__showTargetDesignatorSpottedWarningTimer", 
    "_TimersPanel__stopSound", 
    "_TimersPanel__updateDangerZoneWarningNotification", 
    "_TimersPanel__updateHealingTimer", 
    "_TimersPanel__updatePanelPosition", 
    "_TimersPanel__updateRepairingTimer", 
    "_TimersPanel__updateSmokeTimer", 
    "_dispose", 
    "_generateMainTimersData", 
    "_generateSecondaryTimersData", 
    "_getInspireSecondaryTimerText", 
    "_getNotificationTimerData", 
    "_getTimersCollectionCls", 
    "_hideTimer", 
    "_onVehicleStateUpdated", 
    "_populate", 
    "_showDeathZoneTimer", 
    "_showDestroyTimer", 
    "_showTimer", 
    "_updateInspireTimer", 
    "lobbyContext", 
    "sessionProvider"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta", 
    "gui.shared.utils.MethodsRules.MethodsRules"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__hasOverlappingMechanic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vTypeDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__hideAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__initData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__onCameraChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__onCrosshairViewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__playDeathZoneSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__playStunSoundIfNeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__setFireInVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInFire)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__setVehicleInMapDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__setVehicleInWaringZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__showCaptureBlockTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__showStunTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__showTargetDesignatorSpottedWarningTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__stopSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__updateDangerZoneWarningNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__updateHealingTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSourceVehicle, isInactivation, endTime, duration, senderKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__updatePanelPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__updateRepairingTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSourceVehicle, isInactivation, endTime, duration, senderKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__updateSmokeTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, smokeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._generateMainTimersData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._generateSecondaryTimersData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._getInspireSecondaryTimerText

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._getNotificationTimerData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._getTimersCollectionCls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._hideTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._showDeathZoneTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._showDestroyTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._showTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._updateInspireTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.VEHICLE_VIEW_STATE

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

### grinch.gui.Scaleform.daapi.view.battle.timers_panel._CHASED_BY_MISSILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

chasedByMissile

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel._DART_STUN_UI_TIMER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dartStun

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel._FLARE_MARK_UI_TIMER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

flareMark

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel._FREEZING_ZONE_UI_TIMER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

freezingZone

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel._HEALING_INTERRUPTED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

healingInterrupted

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel._TIMER_STATES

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

## Relationships

- grinch.gui.Scaleform.daapi.view.battle.timers_panel - **IMPORTS** -> grinch.gui.battle_control.grinch_battle_constants (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **INHERITS** -> gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **INHERITS** -> gui.shared.utils.MethodsRules.MethodsRules (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._showDestroyTimer (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__initData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__updateSmokeTimer (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__setFireInVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__showCaptureBlockTimer (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._showDeathZoneTimer (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__onVehicleControlling (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__setVehicleInMapDeathZone (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._updateInspireTimer (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__updateDangerZoneWarningNotification (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__onCrosshairViewChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__updatePanelPosition (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__hasOverlappingMechanic (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._onVehicleStateUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__showStunTimer (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._getNotificationTimerData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._hideTimer (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__stopSound (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._getInspireSecondaryTimerText (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__hideAll (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__playDeathZoneSound (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._generateMainTimersData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__updateHealingTimer (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._dispose (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._generateSecondaryTimersData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._populate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__showTargetDesignatorSpottedWarningTimer (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._getTimersCollectionCls (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__updateRepairingTimer (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__playStunSoundIfNeed (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__onCameraChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__setVehicleInWaringZone (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._showTimer (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.BATTLE_NOTIFICATIONS_TIMER_LINKAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel._TIMER_STATES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TIMER_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.BATTLE_NOTIFICATIONS_TIMER_COLORS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.GrinchTimersPanel - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.GrinchTimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.GrinchTimersPanel._generateMainTimersData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.GrinchTimersPanel - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.timers_panel.GrinchTimersPanel._onVehicleStateUpdated (Runtime class dictionary)