# comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins
- **Objects:** 147
- **Updated:** 2026-12-02 10:58:30

## Objects

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/markers2d/plugins.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BATTLE_MARKER_STATES", 
    "BigWorld", 
    "Comp7CoreKeys", 
    "Comp7SettingsPlugin", 
    "Comp7VehicleMarkerPlugin", 
    "FEEDBACK_EVENT_ID", 
    "INVALID_TIMESTAMP", 
    "MARKERS", 
    "ROLE_TYPE", 
    "ROLE_TYPE_TO_LABEL", 
    "SettingsPlugin", 
    "VehicleMarkerPlugin", 
    "_COMP7_STATUS_EFFECTS_PRIORITY", 
    "absolute_import", 
    "avatar_getter", 
    "settings", 
    "viewitems"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.ARENA_PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.BATTLE_MARKER_STATES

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

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7CoreKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ROLE_SKILL_LEVEL", 
    "VOIP_CONNECTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7CoreKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7CoreKeys"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7SettingsPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_Comp7SettingsPlugin__ADDITIONAL_SETTINGS", 
    "_Comp7SettingsPlugin__ADDITIONAL_SETTINGS_BEFORE_BATTLE", 
    "_Comp7SettingsPlugin__BEFORE_BATTLE_OVERRIDES", 
    "_Comp7SettingsPlugin__onArenaPeriodChange", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7SettingsPlugin._Comp7SettingsPlugin__onArenaPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7SettingsPlugin"
}

**Additional Topics:** Battle Logic

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7SettingsPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7SettingsPlugin"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7SettingsPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7SettingsPlugin"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_Comp7VehicleMarkerPlugin__onBattleStarted", 
    "_Comp7VehicleMarkerPlugin__onTeammateSelectionStatuses", 
    "_Comp7VehicleMarkerPlugin__setIsPlayerLoaded", 
    "_Comp7VehicleMarkerPlugin__setModeSpecificData", 
    "_Comp7VehicleMarkerPlugin__setRole", 
    "_Comp7VehicleMarkerPlugin__setRoleSkillLevel", 
    "_Comp7VehicleMarkerPlugin__updateAbilityMarker", 
    "_Comp7VehicleMarkerPlugin__updateAggressiveDetectionMarker", 
    "_Comp7VehicleMarkerPlugin__updateAllySupportMarker", 
    "_Comp7VehicleMarkerPlugin__updateAoeHealMarker", 
    "_Comp7VehicleMarkerPlugin__updateAoeInspireMarker", 
    "_Comp7VehicleMarkerPlugin__updateBerserkMarker", 
    "_Comp7VehicleMarkerPlugin__updateConcentrationMarker", 
    "_Comp7VehicleMarkerPlugin__updateConfirmedMarker", 
    "_Comp7VehicleMarkerPlugin__updateFastRechargeMarker", 
    "_Comp7VehicleMarkerPlugin__updateHunterMarker", 
    "_Comp7VehicleMarkerPlugin__updateIlluminationFlareSpottedMarker", 
    "_Comp7VehicleMarkerPlugin__updateJuggernautMarker", 
    "_Comp7VehicleMarkerPlugin__updateMarchMarker", 
    "_Comp7VehicleMarkerPlugin__updatePointReconMarker", 
    "_Comp7VehicleMarkerPlugin__updateRedLineMarker", 
    "_Comp7VehicleMarkerPlugin__updateRiskyAttackBuffMarker", 
    "_Comp7VehicleMarkerPlugin__updateRiskyAttackHealMarker", 
    "_Comp7VehicleMarkerPlugin__updateSniperMarker", 
    "_Comp7VehicleMarkerPlugin__updateSureShotMarker", 
    "_getGuiPropsName", 
    "_getMarkerStatusPriority", 
    "_getMarkerSymbol", 
    "_onVehicleFeedbackReceived", 
    "_setMarkerInitialState", 
    "invalidateVehicleStatus", 
    "start", 
    "stop", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
  ]
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__onBattleStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__onTeammateSelectionStatuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__setIsPlayerLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__setModeSpecificData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__setRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__setRoleSkillLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateAbilityMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateAggressiveDetectionMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateAllySupportMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateAoeHealMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateAoeInspireMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateBerserkMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateConcentrationMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateConfirmedMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, isShown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateFastRechargeMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateHunterMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateIlluminationFlareSpottedMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateJuggernautMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateMarchMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updatePointReconMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateRedLineMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateRiskyAttackBuffMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateRiskyAttackHealMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateSniperMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateSureShotMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._getGuiPropsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo, guiProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._getMarkerStatusPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._getMarkerSymbol

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, vehicleID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._setMarkerInitialState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.FEEDBACK_EVENT_ID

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

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.INVALID_TIMESTAMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.MARKERS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ALLY", 
    "DEAD", 
    "ENEMY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.ROLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ATSPG_ASSAULT", 
    "ATSPG_SNIPER", 
    "ATSPG_SUPPORT", 
    "ATSPG_UNIVERSAL", 
    "HT_ASSAULT", 
    "HT_BREAK", 
    "HT_SUPPORT", 
    "HT_UNIVERSAL", 
    "LT_SCOUT", 
    "LT_SUPPORT", 
    "LT_UNIVERSAL", 
    "MT_ASSAULT", 
    "MT_SNIPER", 
    "MT_SUPPORT", 
    "MT_UNIVERSAL", 
    "NOT_DEFINED", 
    "SPG"
  ], 
  "bases": []
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.SettingsPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SettingsPlugin__onScaleChanged", 
    "_SettingsPlugin__onSettingsChanged", 
    "_SettingsPlugin__setColorsSchemes", 
    "_additionalSettings", 
    "_overrides", 
    "_setMarkerSettings", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.SettingsPlugin._SettingsPlugin__onScaleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.SettingsPlugin"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.SettingsPlugin._SettingsPlugin__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.SettingsPlugin"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.SettingsPlugin._SettingsPlugin__setColorsSchemes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.SettingsPlugin"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.SettingsPlugin._setMarkerSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.SettingsPlugin"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.SettingsPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.SettingsPlugin"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.SettingsPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.SettingsPlugin"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 107, 
  "attribute_names": [
    "_VehicleMarkerPlugin__addMarkerToPool", 
    "_VehicleMarkerPlugin__callbackIDs", 
    "_VehicleMarkerPlugin__canUpdateStatus", 
    "_VehicleMarkerPlugin__checkInspireMarker", 
    "_VehicleMarkerPlugin__followingIgnoredTank", 
    "_VehicleMarkerPlugin__getVehicleMarkerPositionByVehicleID", 
    "_VehicleMarkerPlugin__handleCallback", 
    "_VehicleMarkerPlugin__hide", 
    "_VehicleMarkerPlugin__invalidateCurrentVehicle", 
    "_VehicleMarkerPlugin__isFPVVehicle", 
    "_VehicleMarkerPlugin__isStatusActive", 
    "_VehicleMarkerPlugin__isVehicleFocusAllowed", 
    "_VehicleMarkerPlugin__makeMarkerSticky", 
    "_VehicleMarkerPlugin__markerHitStates", 
    "_VehicleMarkerPlugin__onCameraChanged", 
    "_VehicleMarkerPlugin__onEquipmentComponentUpdated", 
    "_VehicleMarkerPlugin__onPlayerSpeaking", 
    "_VehicleMarkerPlugin__onRemoveCommandReceived", 
    "_VehicleMarkerPlugin__onSettingsChanged", 
    "_VehicleMarkerPlugin__onTeamChanged", 
    "_VehicleMarkerPlugin__onVehicleInFocus", 
    "_VehicleMarkerPlugin__onVehicleMarkerAdded", 
    "_VehicleMarkerPlugin__onVehicleMarkerRemoved", 
    "_VehicleMarkerPlugin__onVehicleModelChanged", 
    "_VehicleMarkerPlugin__removeMarkerCallback", 
    "_VehicleMarkerPlugin__removeMarkerCallbacks", 
    "_VehicleMarkerPlugin__setEntityName", 
    "_VehicleMarkerPlugin__setInFocusForPlayer", 
    "_VehicleMarkerPlugin__setupDynamic", 
    "_VehicleMarkerPlugin__showActionMarker", 
    "_VehicleMarkerPlugin__showDamageIcon", 
    "_VehicleMarkerPlugin__statusCompareFunction", 
    "_VehicleMarkerPlugin__stopActionMarker", 
    "_VehicleMarkerPlugin__targetedMarkerFromCppID", 
    "_VehicleMarkerPlugin__targetedTankMarkerID", 
    "_VehicleMarkerPlugin__updateDebuffMarker", 
    "_VehicleMarkerPlugin__updateFLRegenerationKitMarker", 
    "_VehicleMarkerPlugin__updateHealingMarker", 
    "_VehicleMarkerPlugin__updatePassiveEngineeringMarker", 
    "_VehicleMarkerPlugin__updateStealthRadarMarker", 
    "_addMarkerTimer", 
    "_clazz", 
    "_destroyVehicleMarker", 
    "_getActiveCommandTime", 
    "_getCullDistanceForVehicle", 
    "_getGuiPropsName", 
    "_getHitState", 
    "_getHitStateVO", 
    "_getImprovedRammingAnimationDamage", 
    "_getMarker2dType", 
    "_getMarkerFromTargetID", 
    "_getMarkerStatusPriority", 
    "_getMarkerSymbol", 
    "_getVehicleClassTag", 
    "_getVehicleDamageType", 
    "_getVehicleLevel", 
    "_getVehicleName", 
    "_hideVehicleMarker", 
    "_isSquadIndicatorEnabled", 
    "_markerTimers", 
    "_markers", 
    "_markersStates", 
    "_needsMarker", 
    "_onChatCommandTargetUpdate", 
    "_onReplyFeedbackReceived", 
    "_onSightPointerSpotted", 
    "_onVehicleFeedbackReceived", 
    "_onVehicleStateUpdated", 
    "_playerVehicleID", 
    "_removeMarkerTimer", 
    "_restoreMarker", 
    "_setHealthMarker", 
    "_setMarkerInitialState", 
    "_setMarkerRenderInfoWithArguments", 
    "_setVehicleInfo", 
    "_setVehicleInfoMarker", 
    "_setupHealth", 
    "_updateHealthMarker", 
    "_updateInspireMarker", 
    "_updateMarkerState", 
    "_updateMarkerTimer", 
    "_updateRepairingMarker", 
    "_updateStatusEffectTimer", 
    "_updateStatusMarkerState", 
    "_updateStunMarker", 
    "_updateVehicleHealth", 
    "addVehicleInfo", 
    "bwProto", 
    "getMarkerSubtype", 
    "getMarkerType", 
    "getTargetIDFromMarkerID", 
    "getVehicleMarker", 
    "getVehicleMarkerID", 
    "hideMarkerTimer", 
    "invalidateArenaInfo", 
    "invalidatePlayerStatus", 
    "invalidateVehiclesInfo", 
    "showMarkerTimer", 
    "start", 
    "stop", 
    "updateMarkerTimer", 
    "updateTargetDesignatorSpottedMarkerTimer", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__addMarkerToPool

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__canUpdateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__checkInspireMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__getVehicleMarkerPositionByVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD, Vehicles

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__handleCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handle, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__invalidateCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isFPVVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isStatusActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (statusID, activeStatuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isVehicleFocusAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focusedMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__makeMarkerSticky

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, setSticky, isOneShot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onCameraChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onEquipmentComponentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, vehicleID, equipmentInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onPlayerSpeaking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onRemoveCommandReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onTeamChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleInFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, entityInFocusData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD, Vehicles

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleMarkerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vProxy, vInfo, guiProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleMarkerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleModelChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, matrixProvider)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__removeMarkerCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__removeMarkerCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setEntityName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setInFocusForPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldTargetID, oldTargetType, newTargetID, newTargetType, isOneShot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setupDynamic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__showActionMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handle, newAction, vehicleID, numberOfReplies, isTargetForPlayer, isPermanent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__statusCompareFunction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__stopActionMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateDebuffMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateFLRegenerationKitMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateHealingMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updatePassiveEngineeringMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateStealthRadarMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._addMarkerTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._destroyVehicleMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._getActiveCommandTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._getCullDistanceForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._getGuiPropsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo, guiProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._getHitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._getHitStateVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._getImprovedRammingAnimationDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._getMarker2dType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._getMarkerFromTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._getMarkerStatusPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._getMarkerSymbol

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._getVehicleClassTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._getVehicleDamageType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerInfo, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._getVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._getVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nameParts, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._hideVehicleMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._needsMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._onChatCommandTargetUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, chatCommandStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._onReplyFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, replierID, markerType, oldReplyCount, newReplyCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._onSightPointerSpotted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, vehicleID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._removeMarkerTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._restoreMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, vProxy, vInfo, guiProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._setHealthMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, newHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._setMarkerInitialState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._setMarkerRenderInfoWithArguments

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._setVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, vInfo, guiProps, nameParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD, Vehicles

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._setVehicleInfoMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD, Vehicles

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._setupHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._updateHealthMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, newHealth, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._updateInspireMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._updateMarkerState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._updateMarkerTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._updateRepairingMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._updateStatusEffectTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handle, statusID, leftTime, animated)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._updateStatusMarkerState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._updateStunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._updateVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, newHealth, aInfo, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD, Vehicles

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.getMarkerSubtype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.getMarkerType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.getTargetIDFromMarkerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.getVehicleMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.getVehicleMarkerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.hideMarkerTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Logic, Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.invalidatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.showMarkerTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.updateMarkerTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handle, leftTime, animated, statusID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.updateTargetDesignatorSpottedMarkerTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setupDynamic (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__statusCompareFunction (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._setupHealth (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._getMarkerFromTargetID (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isVehicleFocusAllowed (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._setMarkerRenderInfoWithArguments (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onEquipmentComponentUpdated (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._setHealthMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onTeamChanged (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__invalidateCurrentVehicle (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._getVehicleClassTag (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._getVehicleName (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__getVehicleMarkerPositionByVehicleID (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._updateInspireMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._updateStatusEffectTimer (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._getHitState (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._hideVehicleMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.start (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.invalidateVehiclesInfo (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setEntityName (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleInFocus (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._getMarkerStatusPriority (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.updateTargetDesignatorSpottedMarkerTimer (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleMarkerRemoved (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._addMarkerTimer (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._onChatCommandTargetUpdate (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._updateRepairingMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isFPVVehicle (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.stop (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._getVehicleLevel (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._getMarker2dType (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._needsMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._setVehicleInfoMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.getTargetIDFromMarkerID (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._updateMarkerState (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__removeMarkerCallback (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._setMarkerInitialState (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleModelChanged (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._removeMarkerTimer (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._getActiveCommandTime (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onCameraChanged (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.addVehicleInfo (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isStatusActive (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__showActionMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.getVehicleMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._onReplyFeedbackReceived (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__removeMarkerCallbacks (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateFLRegenerationKitMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._updateHealthMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.invalidatePlayerStatus (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__canUpdateStatus (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._updateMarkerTimer (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._getGuiPropsName (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.invalidateArenaInfo (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__handleCallback (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._onVehicleFeedbackReceived (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.showMarkerTimer (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.hideMarkerTimer (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onSettingsChanged (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._getHitStateVO (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateStealthRadarMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._onVehicleStateUpdated (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.getMarkerType (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._updateStatusMarkerState (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.updateMarkerTimer (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onRemoveCommandReceived (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._onSightPointerSpotted (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._setVehicleInfo (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._destroyVehicleMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__hide (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._getVehicleDamageType (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._getImprovedRammingAnimationDamage (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__checkInspireMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updatePassiveEngineeringMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__stopActionMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._getCullDistanceForVehicle (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleMarkerAdded (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateDebuffMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onPlayerSpeaking (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._getMarkerSymbol (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__addMarkerToPool (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateHealingMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._updateVehicleHealth (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.getVehicleMarkerID (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.updateVehiclesInfo (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._restoreMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin.getMarkerSubtype (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setInFocusForPlayer (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._updateStunMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__makeMarkerSticky (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins - **IMPORTS** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.settings (Runtime module namespace reference)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7CoreKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7CoreKeys - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7CoreKeys._member_type_ (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.FEEDBACK_EVENT_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.MARKERS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.SettingsPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.SettingsPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.SettingsPlugin._SettingsPlugin__onSettingsChanged (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.SettingsPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.SettingsPlugin._SettingsPlugin__onScaleChanged (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.SettingsPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.SettingsPlugin.stop (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.SettingsPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.SettingsPlugin._setMarkerSettings (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.SettingsPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.SettingsPlugin.start (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.SettingsPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.SettingsPlugin._SettingsPlugin__setColorsSchemes (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateBerserkMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateRiskyAttackHealMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._getGuiPropsName (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateSniperMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__setRole (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._onVehicleFeedbackReceived (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__setIsPlayerLoaded (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateAoeInspireMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateFastRechargeMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateConcentrationMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__onBattleStarted (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__setRoleSkillLevel (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin.start (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateAoeHealMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateRiskyAttackBuffMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._getMarkerStatusPriority (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._getMarkerSymbol (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateAllySupportMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin.stop (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__onTeammateSelectionStatuses (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateAggressiveDetectionMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin.invalidateVehicleStatus (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateHunterMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateJuggernautMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateConfirmedMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateMarchMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._setMarkerInitialState (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateRedLineMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateAbilityMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__setModeSpecificData (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin.updateVehiclesInfo (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateSureShotMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updatePointReconMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7VehicleMarkerPlugin._Comp7VehicleMarkerPlugin__updateIlluminationFlareSpottedMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.BATTLE_MARKER_STATES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7SettingsPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7SettingsPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7SettingsPlugin._Comp7SettingsPlugin__onArenaPeriodChange (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7SettingsPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7SettingsPlugin.stop (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7SettingsPlugin - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins.Comp7SettingsPlugin.start (Runtime class dictionary)