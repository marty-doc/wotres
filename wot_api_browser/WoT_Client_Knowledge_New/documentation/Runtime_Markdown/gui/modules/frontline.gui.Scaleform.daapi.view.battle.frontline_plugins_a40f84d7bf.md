# frontline.gui.Scaleform.daapi.view.battle.frontline_plugins

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.Scaleform.daapi.view.battle.frontline_plugins
- **Objects:** 98
- **Updated:** 2026-12-02 10:59:03

## Objects

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_plugins.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE_MARKER_STATES", 
    "FrontlineRespawnableVehicleMarkerPlugin", 
    "FrontlineVehicleMarkerPlugin", 
    "VehicleMarkerPlugin", 
    "_FRONTLINE_STATUS_EFFECTS_PRIORITY", 
    "absolute_import"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.BATTLE_MARKER_STATES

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineRespawnableVehicleMarkerPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_hideVehicleMarker", 
    "start"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineVehicleMarkerPlugin"
  ]
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineRespawnableVehicleMarkerPlugin._hideVehicleMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineRespawnableVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineRespawnableVehicleMarkerPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineRespawnableVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineVehicleMarkerPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getMarkerStatusPriority"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
  ]
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineVehicleMarkerPlugin._getMarkerStatusPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__addMarkerToPool

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__canUpdateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__checkInspireMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__getVehicleMarkerPositionByVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD, Vehicles

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__handleCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handle, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__invalidateCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isFPVVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isStatusActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (statusID, activeStatuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isVehicleFocusAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focusedMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__makeMarkerSticky

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, setSticky, isOneShot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onCameraChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onEquipmentComponentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, vehicleID, equipmentInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onPlayerSpeaking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onRemoveCommandReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onTeamChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleInFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, entityInFocusData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD, Vehicles

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleMarkerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vProxy, vInfo, guiProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleMarkerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleModelChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, matrixProvider)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__removeMarkerCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__removeMarkerCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setEntityName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setInFocusForPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldTargetID, oldTargetType, newTargetID, newTargetType, isOneShot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setupDynamic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__showActionMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handle, newAction, vehicleID, numberOfReplies, isTargetForPlayer, isPermanent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__statusCompareFunction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__stopActionMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateDebuffMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateFLRegenerationKitMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateHealingMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updatePassiveEngineeringMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateStealthRadarMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._addMarkerTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._destroyVehicleMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getActiveCommandTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getCullDistanceForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getGuiPropsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo, guiProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getHitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getHitStateVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getImprovedRammingAnimationDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getMarker2dType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getMarkerFromTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getMarkerStatusPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getMarkerSymbol

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getVehicleClassTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getVehicleDamageType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerInfo, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nameParts, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._hideVehicleMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._needsMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._onChatCommandTargetUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, chatCommandStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._onReplyFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, replierID, markerType, oldReplyCount, newReplyCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._onSightPointerSpotted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, vehicleID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._removeMarkerTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._restoreMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, vProxy, vInfo, guiProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._setHealthMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, newHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._setMarkerInitialState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._setMarkerRenderInfoWithArguments

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._setVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, vInfo, guiProps, nameParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD, Vehicles

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._setVehicleInfoMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD, Vehicles

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._setupHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateHealthMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, newHealth, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateInspireMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateMarkerState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateMarkerTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateRepairingMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateStatusEffectTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handle, statusID, leftTime, animated)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateStatusMarkerState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateStunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, newHealth, aInfo, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD, Vehicles

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.getMarkerSubtype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.getMarkerType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.getTargetIDFromMarkerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.getVehicleMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.getVehicleMarkerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.hideMarkerTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Logic, Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.invalidatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.showMarkerTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.updateMarkerTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handle, leftTime, animated, statusID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.updateTargetDesignatorSpottedMarkerTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

## Relationships

- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineVehicleMarkerPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineVehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineVehicleMarkerPlugin._getMarkerStatusPriority (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setupDynamic (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__statusCompareFunction (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._setupHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getMarkerFromTargetID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isVehicleFocusAllowed (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._setMarkerRenderInfoWithArguments (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onEquipmentComponentUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._setHealthMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onTeamChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__invalidateCurrentVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getVehicleClassTag (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getVehicleName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__getVehicleMarkerPositionByVehicleID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateInspireMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateStatusEffectTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getHitState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._hideVehicleMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.invalidateVehiclesInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setEntityName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleInFocus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getMarkerStatusPriority (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.updateTargetDesignatorSpottedMarkerTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleMarkerRemoved (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._addMarkerTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._onChatCommandTargetUpdate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateRepairingMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isFPVVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getVehicleLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getMarker2dType (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._needsMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._setVehicleInfoMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.getTargetIDFromMarkerID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateMarkerState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__removeMarkerCallback (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._setMarkerInitialState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleModelChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._removeMarkerTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getActiveCommandTime (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onCameraChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.addVehicleInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isStatusActive (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__showActionMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.getVehicleMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._onReplyFeedbackReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__removeMarkerCallbacks (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateFLRegenerationKitMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateHealthMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.invalidatePlayerStatus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__canUpdateStatus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateMarkerTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getGuiPropsName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.invalidateArenaInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__handleCallback (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._onVehicleFeedbackReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.showMarkerTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.hideMarkerTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onSettingsChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getHitStateVO (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateStealthRadarMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._onVehicleStateUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.getMarkerType (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateStatusMarkerState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.updateMarkerTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onRemoveCommandReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._onSightPointerSpotted (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._setVehicleInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._destroyVehicleMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__hide (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getVehicleDamageType (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getImprovedRammingAnimationDamage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__checkInspireMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updatePassiveEngineeringMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__stopActionMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getCullDistanceForVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleMarkerAdded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateDebuffMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onPlayerSpeaking (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._getMarkerSymbol (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__addMarkerToPool (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateHealingMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateVehicleHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.getVehicleMarkerID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.updateVehiclesInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._restoreMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin.getMarkerSubtype (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setInFocusForPlayer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._updateStunMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__makeMarkerSticky (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineRespawnableVehicleMarkerPlugin - **INHERITS** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineVehicleMarkerPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineRespawnableVehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineRespawnableVehicleMarkerPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineRespawnableVehicleMarkerPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.FrontlineRespawnableVehicleMarkerPlugin._hideVehicleMarker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_plugins.BATTLE_MARKER_STATES - **INHERITS** -> __builtin__.object (Runtime class __bases__)