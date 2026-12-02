# gui.Scaleform.daapi.view.battle.shared.crosshair.plugins

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.crosshair.plugins
- **Objects:** 350
- **Updated:** 2026-12-02 11:00:45

## Objects

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 164, 
  "attribute_names": [
    "AIM", 
    "AUTOLOADERBOOSTVIEWSTATES", 
    "AUTORELOADER_SURGE_STATE", 
    "AccuracyStacksPlugin", 
    "AimDamagePlugin", 
    "AimDistancePlugin", 
    "AmmoPlugin", 
    "ArtyCameraDistancePlugin", 
    "AutoReloadingBoostStates", 
    "AutoreloaderSurgePlugin", 
    "AuxiliaryRocketLauncherPlugin", 
    "BattleFuryPlugin", 
    "BattleReplay", 
    "BigWorld", 
    "CLIP_RELOADING_TYPES", 
    "CROSSHAIR_CONSTANTS", 
    "CROSSHAIR_VIEW_ID", 
    "CTRL_MODE_NAME", 
    "CameraTransitionPlugin", 
    "ChargePlugin", 
    "ChargeableBurstPlugin", 
    "ContainersListener", 
    "CorePlugin", 
    "CrosshairPlugin", 
    "CrosshairUpdatersPlugin", 
    "CurrentShellDamageUpdater", 
    "DUALGUN_CHARGER_STATUS", 
    "DUAL_GUN_MARKER_STATE", 
    "DevShotResultIndicatorPlugin", 
    "Dict", 
    "DualAccuracyGunPlugin", 
    "DualAccuracyUpdater", 
    "DualGunPlugin", 
    "DualGunSoundEvents", 
    "ENTITY_IN_FOCUS_TYPE", 
    "EVENT_BUS_SCOPE", 
    "EventBusPlugin", 
    "GAME", 
    "GRAPHICS", 
    "GUI_SETTINGS", 
    "GameEvent", 
    "GunMarkersInvalidatePlugin", 
    "IBattleSessionProvider", 
    "IDualAccuracyView", 
    "IMechanicPassengerView", 
    "IMechanicStatesListenerLogic", 
    "INGAME_GUI", 
    "IPlugin", 
    "IS_DEVELOPMENT", 
    "ISettingsCore", 
    "IShootingReactionsView", 
    "ITwinGunView", 
    "IVehicleTrackedMechanicsView", 
    "IntEnum", 
    "Iterable", 
    "List", 
    "LowChargeShotPlugin", 
    "LowChargeShotReloadingState", 
    "MS_IN_SECOND", 
    "MutableDamagePlugin", 
    "NET_TYPE_OVERRIDE", 
    "Optional", 
    "OverheatStacksPlugin", 
    "PluginsCollection", 
    "PropellantGunPlugin", 
    "PythonTimer", 
    "R", 
    "ReticlePillboxPlugin", 
    "SERVER_TICK_LENGTH", 
    "SHELL_QUANTITY_UNKNOWN", 
    "SHELL_SET_RESULT", 
    "SHOT_RESULT_TO_ALT_COLOR", 
    "SHOT_RESULT_TO_DEFAULT_COLOR", 
    "SPGAim", 
    "SPGShotIndicatorState", 
    "SPGShotResultData", 
    "SPGShotResultEnum", 
    "SPGShotResultIndicatorPlugin", 
    "STATIONARY_RELOAD_STATE", 
    "SettingsPlugin", 
    "ShellCalibrationPlugin", 
    "ShootingReactionsUpdater", 
    "ShotDonePlugin", 
    "ShotResultIndicatorPlugin", 
    "SiegeModePlugin", 
    "SoftException", 
    "SoundGroups", 
    "SpeedometerWheeledTech", 
    "StanceDancePlugin", 
    "StationaryReloadingPlugin", 
    "TYPE_CHECKING", 
    "TemperatureHeatingZonesPlugin", 
    "TimeInterval", 
    "TwinGunPlugin", 
    "TwinGunUpdater", 
    "Type", 
    "VEHICLE_MISC_STATUS", 
    "VEHICLE_VIEW_STATE", 
    "VehicleMechanicCrosshairPlugin", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "VehicleMechanicPassengerUpdater", 
    "VehicleMechanicStatesUpdater", 
    "VehicleMechanicsPlugin", 
    "VehicleStatePlugin", 
    "VehicleTrackedMechanicsUpdater", 
    "ViewUpdatersCollection", 
    "_ASAutoReloadProxy", 
    "_AmmoSettings", 
    "_CassetteSettings", 
    "_DEVICE_ENGINE_NAME", 
    "_DEVICE_REPAIRED", 
    "_DistancePlugin", 
    "_FET", 
    "_LISTENING_SETTINGS", 
    "_PythonAutoReloadProxy", 
    "_PythonAutoloaderBoostTicker", 
    "_PythonClipLoadingTicker", 
    "_PythonReloadTicker", 
    "_PythonShellInGunTicker", 
    "_PythonTicker", 
    "_ReloadingAnimationsProxy", 
    "_SETTINGS_KEYS", 
    "_SETTINGS_KEY_TO_VIEW_ID", 
    "_SETTINGS_VIEWS", 
    "_SIEGE_STATE", 
    "_TARGET_UPDATE_INTERVAL", 
    "_VIEW_CONSTANTS", 
    "_VIEW_ID_TO_SETTINGS_KEY", 
    "_createAmmoSettings", 
    "_logger", 
    "_makeSettingsVO", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "chooseSetting", 
    "computeDamageAtDist", 
    "createPlugins", 
    "crosshair_proxy", 
    "decimal_round", 
    "defaultdict", 
    "dependency", 
    "deque", 
    "division", 
    "eventHandler", 
    "g_eventBus", 
    "g_playerEvents", 
    "g_replayEvents", 
    "getHealthPercent", 
    "gun_marker_ctrl", 
    "hasVehicleDescrMechanic", 
    "logging", 
    "makeHtmlString", 
    "math", 
    "namedtuple", 
    "round_py2_style_int", 
    "takewhile", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AUTORELOADER_SURGE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "CHARGING", 
    "IN_USE", 
    "MAX_CHARGES", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_AccuracyStacksPlugin__update", 
    "_clearParentState", 
    "_getViewUpdaters", 
    "onStatePrepared", 
    "onStateTransition"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin._AccuracyStacksPlugin__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin._clearParentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin._getViewUpdaters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin.onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_AGGREGATION_COUNT", 
    "_AGGREGATION_DELTA", 
    "_AimDamagePlugin__collectDamageEvent", 
    "_AimDamagePlugin__damageEvents", 
    "_AimDamagePlugin__gunInstallations", 
    "_AimDamagePlugin__hasDamageReferences", 
    "_AimDamagePlugin__highDamageReference", 
    "_AimDamagePlugin__invalidateAimDamage", 
    "_AimDamagePlugin__invalidateCurrentShell", 
    "_AimDamagePlugin__invalidateCurrentVehicle", 
    "_AimDamagePlugin__invalidateDamageReferences", 
    "_AimDamagePlugin__mediumDamageReference", 
    "_AimDamagePlugin__onVehicleFeedbackReceived", 
    "_AimDamagePlugin__shellDamage", 
    "_AimDamagePlugin__updateAimDamageStage", 
    "_AimDamagePlugin__vehicleDamageRate", 
    "_DAMAGE_EVENTS", 
    "_HIGH_DAMAGE_RATE", 
    "_MEDIUM_DAMAGE_RATE", 
    "_invalidateAimDamage", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._AimDamagePlugin__collectDamageEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, damage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._AimDamagePlugin__invalidateAimDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._AimDamagePlugin__invalidateCurrentShell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._AimDamagePlugin__invalidateCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._AimDamagePlugin__invalidateDamageReferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._AimDamagePlugin__onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, _, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._AimDamagePlugin__updateAimDamageStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, damage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._invalidateAimDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunInstallationIndex, damage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_AimDistancePlugin__onVehicleFeedbackReceived", 
    "_AimDistancePlugin__startTrack", 
    "_AimDistancePlugin__stopTrack", 
    "_AimDistancePlugin__trackID", 
    "_onCrosshairViewChanged", 
    "_update", 
    "_updateGunMarkerDistance", 
    "_updateTargetDistance", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin._AimDistancePlugin__onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, vehicleID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin._AimDistancePlugin__startTrack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin._AimDistancePlugin__stopTrack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin._onCrosshairViewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin._updateGunMarkerDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin._updateTargetDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoReloadingBoostStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CHARGED", 
    "CHARGING", 
    "INAPPLICABLE", 
    "NOT_ACTIVE", 
    "UNAVAILABLE", 
    "WAITING_FOR_START"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_AutoreloaderSurgePlugin__update", 
    "_clearParentState", 
    "_getViewUpdaters", 
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin._AutoreloaderSurgePlugin__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin._clearParentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin._getViewUpdaters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin.onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin.onStateTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_AuxiliaryRocketLauncherPlugin__updateAimingMode", 
    "_clearParentState", 
    "_getViewUpdaters", 
    "onStatePrepared", 
    "onStateTransition"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin._AuxiliaryRocketLauncherPlugin__updateAimingMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin._clearParentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin._getViewUpdaters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin.onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_BattleFuryPlugin__update", 
    "_clearParentState", 
    "_getViewUpdaters", 
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin._BattleFuryPlugin__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin._clearParentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin._getViewUpdaters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin.onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin.onStateTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CROSSHAIR_VIEW_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ARCADE", 
    "POSTMORTEM", 
    "SNIPER", 
    "STRATEGIC", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CameraTransitionPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_CameraTransitionPlugin__onSniperCameraTransition", 
    "_TRANSITION_SOUNDS", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CameraTransitionPlugin._CameraTransitionPlugin__onSniperCameraTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CameraTransitionPlugin"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CameraTransitionPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CameraTransitionPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CameraTransitionPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CameraTransitionPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_isHideAmmo", 
    "_playSound2D", 
    "sessionProvider", 
    "settingsCore"
  ], 
  "bases": [
    "gui.shared.utils.plugins.IPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin._isHideAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin._playSound2D

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_CurrentShellDamageUpdater__getCurrentShellDamage", 
    "_CurrentShellDamageUpdater__onCurrentShellDamageChanged", 
    "_CurrentShellDamageUpdater__sessionProvider", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater._CurrentShellDamageUpdater__getCurrentShellDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater._CurrentShellDamageUpdater__onCurrentShellDamageChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DUALGUN_CHARGER_STATUS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "APPLIED", 
    "BEFORE_PREPARING", 
    "CANCELED", 
    "PREPARING", 
    "UNAVAILABLE"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_clearParentState", 
    "_getViewUpdaters", 
    "setDualAccuracyState"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin", 
    "gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.IDualAccuracyView"
  ]
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin._clearParentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin._getViewUpdaters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin.setDualAccuracyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_DualAccuracyUpdater__onSetDualAccState", 
    "destroy", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater"
  ]
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater._DualAccuracyUpdater__onSetDualAccState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater.onMechanicComponentCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater.onMechanicComponentReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_DualGunPlugin__getChargeMarkerState", 
    "_DualGunPlugin__isDualGunVehicle", 
    "_DualGunPlugin__onCrosshairViewChanged", 
    "_DualGunPlugin__onMultiGunCollisionsUpdated", 
    "_DualGunPlugin__onVehicleControlling", 
    "_DualGunPlugin__onVehicleStateUpdated", 
    "_DualGunPlugin__updateDualGunChargeState", 
    "_DualGunPlugin__updateDualGunMarkerState", 
    "_DualGunPlugin__updateSiegeState", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__getChargeMarkerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewID, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__onCrosshairViewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__onMultiGunCollisionsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__updateDualGunChargeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__updateDualGunMarkerState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__updateSiegeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, siegeState, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunSoundEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CHARGE_CANCEL", 
    "CHARGE_FAILED", 
    "CHARGE_FX", 
    "CHARGE_PRE", 
    "CHARGE_PROGRESS_STOP", 
    "CHARGE_SOUND_FX_LENGTH", 
    "CHARGE_STARTED", 
    "COOLDOWN_END", 
    "DAULGUN_RELOAD_SNIPER_SWITCH", 
    "NOT_ENOUGH_SHELLS", 
    "RTPC_CHARGE_PROGRESS", 
    "WEAPON_CHANGED", 
    "WEAPON_CHANGED_SOUND_LENGTH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 76, 
  "attribute_names": [
    "ANONYMIZER", 
    "BATTLE_LOADING_INFO", 
    "BATTLE_LOADING_RANKED_INFO", 
    "CAROUSEL_TYPE", 
    "CHAT_CONTACTS_LIST_ONLY", 
    "COMMANDER_CAM", 
    "COMP7_MINIMAP_SIZE", 
    "CUSTOMIZATION_DISPLAY_TYPE", 
    "DATE_TIME_MESSAGE_INDEX", 
    "DISABLE_BATTLE_CHAT", 
    "DISPLAY_PLATOON_MEMBERS", 
    "DOUBLE_CAROUSEL_TYPE", 
    "DYNAMIC_CAMERA", 
    "ENABLE_BATTLE_NOTIFIER", 
    "ENABLE_OL_FILTER", 
    "ENABLE_REPAIR_TIMER", 
    "ENABLE_SERVER_AIM", 
    "ENABLE_SPAM_FILTER", 
    "ENABLE_SPEEDOMETER", 
    "EPIC_RANDOM_PLAYERS_PANELS_STATE", 
    "GAMEPLAY_CTF", 
    "GAMEPLAY_MASK", 
    "HANGAR_CAM_PARALLAX_ENABLED", 
    "HANGAR_CAM_PERIOD", 
    "HULLLOCK_ENABLED", 
    "INCREASED_ZOOM", 
    "INVITES_FROM_FRIENDS", 
    "LENS_EFFECT", 
    "LIMITED_UI_ACTIVE", 
    "LOGIN_SERVER_SELECTION", 
    "MINIMAP_ALPHA", 
    "MINIMAP_ALPHA_ENABLED", 
    "MINIMAP_DRAW_RANGE", 
    "MINIMAP_MAX_VIEW_RANGE", 
    "MINIMAP_MIN_SPOTTING_RANGE", 
    "MINIMAP_SIZE", 
    "MINIMAP_VIEW_RANGE", 
    "NEWBIE_BATTLE_HINTS", 
    "NEWBIE_PREBATTLE_HINTS", 
    "PLAYERS_PANELS_SHOW_LEVELS", 
    "PLAYERS_PANELS_SHOW_TYPES", 
    "PLAYERS_PANELS_STATE", 
    "POSTMORTEM_MODE", 
    "PRE_COMMANDER_CAM", 
    "RECEIVE_CLAN_INVITES_NOTIFICATIONS", 
    "RECEIVE_FRIENDSHIP_REQUEST", 
    "RECEIVE_INVITES_IN_BATTLE", 
    "REPLAY_ENABLED", 
    "SCROLL_SMOOTHING", 
    "SHOW_ARTY_HIT_ON_MAP", 
    "SHOW_DAMAGE_ICON", 
    "SHOW_DATE_MESSAGE", 
    "SHOW_DOGTAG_TO_KILLER", 
    "SHOW_KILLERS_DOGTAG", 
    "SHOW_MARKS_ON_GUN", 
    "SHOW_PERSONAL_ANIMATED_DOGTAG", 
    "SHOW_SECTOR_ON_MAP", 
    "SHOW_TIME_MESSAGE", 
    "SHOW_VECTOR_ON_MAP", 
    "SHOW_VEHICLES_COUNTER", 
    "SHOW_VEHICLE_HP_IN_MINIMAP", 
    "SHOW_VEHICLE_HP_IN_PLAYERS_PANEL", 
    "SHOW_VEH_MODELS_ON_MAP", 
    "SHOW_VICTIMS_DOGTAG", 
    "SNIPER_MODE_BY_SHIFT", 
    "SNIPER_MODE_STABILIZATION", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_ZOOM", 
    "STORE_RECEIVER_IN_BATTLE", 
    "SWITCH_SETUPS_IN_LOADING", 
    "TRAINING_MINIMAP_SIZE", 
    "UNIT_FILTER", 
    "VEHICLE_CAROUSEL_STATS", 
    "W2GT_ENABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IDualAccuracyView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "setDualAccuracyState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IDualAccuracyView.setDualAccuracyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IDualAccuracyView"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1095, 
  "attribute_names": [
    "AIM_ZOOM", 
    "ATTACKREASON_ARTILLERYPROTECTION", 
    "ATTACKREASON_ARTILLERY_SECTOR", 
    "ATTACKREASON_BOMBERS", 
    "BATTLECOMMUNICATION_HINT_DESCRIPTION", 
    "BATTLECOMMUNICATION_HINT_PRESS", 
    "BATTLEENDWARNING_TEXT", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_W2GT_WARNING_GETTINGDATAERROR", 
    "BATTLEMESSENGER_W2GT_WARNING_NODATA", 
    "BATTLEPROGRESS_HINT_DESCRIPTION", 
    "BATTLEPROGRESS_HINT_NOBINDINGKEY", 
    "BATTLEPROGRESS_HINT_PRESS", 
    "BATTLE_NOTIFIER_LOSE", 
    "BATTLE_NOTIFIER_TIE", 
    "BATTLE_NOTIFIER_WIN", 
    "BOT_BOSS", 
    "BOT_ELITE", 
    "BURNOUT_HINT_ENGINEDAMAGED", 
    "BURNOUT_HINT_ENGINEDAMAGEWARNING", 
    "CHAT_EXAMPLE_AFFIRMATIVE", 
    "CHAT_EXAMPLE_ATTACK_ENEMY", 
    "CHAT_EXAMPLE_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_ATK", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_DEF", 
    "CHAT_EXAMPLE_ATTENTION_TO_CELL", 
    "CHAT_EXAMPLE_ATTENTION_TO_POSITION", 
    "CHAT_EXAMPLE_ENUM", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_EAST", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_WEST", 
    "CHAT_EXAMPLE_GOING_THERE", 
    "CHAT_EXAMPLE_HELP_ME", 
    "CHAT_EXAMPLE_HELP_ME_EX", 
    "CHAT_EXAMPLE_NEGATIVE", 
    "CHAT_EXAMPLE_OVERHEATED_GUN", 
    "CHAT_EXAMPLE_POSITIVE", 
    "CHAT_EXAMPLE_RELOADING_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_GUN", 
    "CHAT_EXAMPLE_RELOADING_READY", 
    "CHAT_EXAMPLE_RELOADING_READY_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_UNAVAILABLE", 
    "CHAT_EXAMPLE_SPG_AIM_AREA", 
    "CHAT_EXAMPLE_SUPPORTING_ALLY", 
    "CHAT_EXAMPLE_THANKS", 
    "CHAT_EXAMPLE_TURN_BACK", 
    "CHAT_SHORTCUTS_AFFIRMATIVE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ATTACKING_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_EMPTY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_RELOADING", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_CELL", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION_GRIDINFO", 
    "CHAT_SHORTCUTS_DEFENDING_BASE", 
    "CHAT_SHORTCUTS_DEFENDING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ENUM", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_EAST", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_WEST", 
    "CHAT_SHORTCUTS_GOING_THERE", 
    "CHAT_SHORTCUTS_GOING_THERE_GRIDINFO", 
    "CHAT_SHORTCUTS_HELP_ME", 
    "CHAT_SHORTCUTS_HELP_ME_EX", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_NEGATIVE", 
    "CHAT_SHORTCUTS_OVERHEATED_GUN", 
    "CHAT_SHORTCUTS_POSITIVE", 
    "CHAT_SHORTCUTS_RELOADING_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_GUN", 
    "CHAT_SHORTCUTS_RELOADING_READY", 
    "CHAT_SHORTCUTS_RELOADING_READY_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_UNAVAILABLE", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_EMPTY_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING_GRIDINFO", 
    "CHAT_SHORTCUTS_SUPPORTING_ALLY", 
    "CHAT_SHORTCUTS_THANKS", 
    "CHAT_SHORTCUTS_TURN_BACK", 
    "COLORSETTINGSTIPPANEL_BTNLABEL", 
    "COMMANDERCAM_HINT_DESCRIPTION", 
    "CONSUMABLES_PANEL_EQUIPMENT_COOLDOWNSECONDS", 
    "CONSUMABLES_PANEL_EQUIPMENT_TOOLTIP_EMPTY", 
    "COUNTRIBBONS_MULTISEPARATOR", 
    "CRUISE_CTRL_SPEEDMETRIC", 
    "DAMAGEINDICATOR_FRIENDLYFIRE_NODAMAGELABEL", 
    "DAMAGEINDICATOR_MULTIPLIER", 
    "DAMAGELOG_MULTIPLIER", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_CR", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_HE", 
    "DAMAGELOG_SHELLTYPE_HIGH_EXPLOSIVE", 
    "DAMAGELOG_SHELLTYPE_HOLLOW_CHARGE", 
    "DAMAGE_PANEL_CREW_COMMANDER_DESTROYED", 
    "DAMAGE_PANEL_CREW_COMMANDER_NORMAL", 
    "DAMAGE_PANEL_CREW_DRIVER_DESTROYED", 
    "DAMAGE_PANEL_CREW_DRIVER_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER1_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER2_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER1_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER2_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_NORMAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_NORMAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_NORMAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_ENGINE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_GUN_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_GUN_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_GUN_NORMAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_RADIO_NORMAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TRACK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_NORMAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_WHEEL_NORMAL", 
    "DANGER_ZONE_INDICATOR", 
    "DESTROYTIMER_LIFTOVER", 
    "DEVICES_AMMO_BAY", 
    "DEVICES_CHASSIS", 
    "DEVICES_ENGINE", 
    "DEVICES_FUEL_TANK", 
    "DEVICES_GUN", 
    "DEVICES_LEFT_TRACK", 
    "DEVICES_RADIO", 
    "DEVICES_RIGHT_TRACK", 
    "DEVICES_SURVEING_DEVICE", 
    "DEVICES_TRACK", 
    "DEVICES_TRACK_LEFT", 
    "DEVICES_TRACK_MAIN", 
    "DEVICES_TRACK_OUTER", 
    "DEVICES_TRACK_RIGHT", 
    "DEVICES_TURRET_ROTATOR", 
    "DEVICES_WHEEL", 
    "DEVMAPS_HINT_DESCRIPTION", 
    "DEVMAPS_HINT_PRESS", 
    "DEVMAPS_MAPINFO_INFO", 
    "DEVMAPS_MAPINFO_TEXT", 
    "DISTANCE_METERS", 
    "DYNAMICSQUAD_ALLY_ADD", 
    "DYNAMICSQUAD_ALLY_ANONYMIZED_CLAN", 
    "DYNAMICSQUAD_ALLY_ANONYMIZED_NOCLAN", 
    "DYNAMICSQUAD_ALLY_DISABLED", 
    "DYNAMICSQUAD_ALLY_RECEIVED", 
    "DYNAMICSQUAD_ALLY_WASSENT", 
    "DYNAMICSQUAD_ENEMY_ADD", 
    "DYNAMICSQUAD_ENEMY_DISABLED", 
    "DYNAMICSQUAD_ENEMY_RECEIVED", 
    "DYNAMICSQUAD_ENEMY_WASSENT", 
    "DYNAMICSQUAD_HINT_VOIPTOGGLEKEYLEFT", 
    "DYNAMICSQUAD_HINT_VOIPTOGGLEKEYRIGHT", 
    "DYNAMICSQUAD_INVITE", 
    "EFFICIENCYRIBBONS_AIRSTRIKEDMG", 
    "EFFICIENCYRIBBONS_ARMOR", 
    "EFFICIENCYRIBBONS_ARTILLERYDMG", 
    "EFFICIENCYRIBBONS_ASSISTBYABILITY", 
    "EFFICIENCYRIBBONS_ASSISTSPOT", 
    "EFFICIENCYRIBBONS_ASSISTSTUN", 
    "EFFICIENCYRIBBONS_ASSISTTRACK", 
    "EFFICIENCYRIBBONS_BERSERKER", 
    "EFFICIENCYRIBBONS_BONUSRIBBON", 
    "EFFICIENCYRIBBONS_BURN", 
    "EFFICIENCYRIBBONS_CANNONDMG", 
    "EFFICIENCYRIBBONS_CAPTURE", 
    "EFFICIENCYRIBBONS_CRITS", 
    "EFFICIENCYRIBBONS_DAMAGE", 
    "EFFICIENCYRIBBONS_DAMAGEBYBATTLESHIP", 
    "EFFICIENCYRIBBONS_DAMAGEBYDESTROYER", 
    "EFFICIENCYRIBBONS_DAMAGEBYMINEFIELD", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYCLINGBRANDER", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYCORRODINGSHOT", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYFIRECIRCLE", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYTHUNDERSTRIKE", 
    "EFFICIENCYRIBBONS_DEATHZONE", 
    "EFFICIENCYRIBBONS_DEFENCE", 
    "EFFICIENCYRIBBONS_DEFENDERBONUS", 
    "EFFICIENCYRIBBONS_DESTRUCTIBLEDAMAGED", 
    "EFFICIENCYRIBBONS_DESTRUCTIBLEDESTROYED", 
    "EFFICIENCYRIBBONS_DESTRUCTIBLESDEFENDED", 
    "EFFICIENCYRIBBONS_ENEMYSECTORCAPTURED", 
    "EFFICIENCYRIBBONS_ENUM", 
    "EFFICIENCYRIBBONS_FIREDAMAGEZONE", 
    "EFFICIENCYRIBBONS_HEALTHADDED", 
    "EFFICIENCYRIBBONS_HEROCKET", 
    "EFFICIENCYRIBBONS_KILL", 
    "EFFICIENCYRIBBONS_MINEFIELDZONE", 
    "EFFICIENCYRIBBONS_RAM", 
    "EFFICIENCYRIBBONS_RECEIVEDBURN", 
    "EFFICIENCYRIBBONS_RECEIVEDBYCLINGBRANDER", 
    "EFFICIENCYRIBBONS_RECEIVEDBYCORRODINGSHOT", 
    "EFFICIENCYRIBBONS_RECEIVEDBYFIRECIRCLE", 
    "EFFICIENCYRIBBONS_RECEIVEDBYMINEFIELD", 
    "EFFICIENCYRIBBONS_RECEIVEDBYSMOKE", 
    "EFFICIENCYRIBBONS_RECEIVEDBYTHUNDERSTRIKE", 
    "EFFICIENCYRIBBONS_RECEIVEDCRITS", 
    "EFFICIENCYRIBBONS_RECEIVEDDAMAGE", 
    "EFFICIENCYRIBBONS_RECEIVEDDMGBYSPAWNEDBOT", 
    "EFFICIENCYRIBBONS_RECEIVEDHEROCKET", 
    "EFFICIENCYRIBBONS_RECEIVEDRAM", 
    "EFFICIENCYRIBBONS_RECEIVEDWORLDCOLLISION", 
    "EFFICIENCYRIBBONS_SPAWNEDBOTDMG", 
    "EFFICIENCYRIBBONS_SPOTTED", 
    "EFFICIENCYRIBBONS_STATICDEATHZONE", 
    "EFFICIENCYRIBBONS_STUN", 
    "EFFICIENCYRIBBONS_VEHICLERECOVERY", 
    "EFFICIENCYRIBBONS_WORLDCOLLISION", 
    "EFFICIENCYRIBBONS_ZONEBLIZZARD", 
    "EFFICIENCYRIBBONS_ZONEFIRE", 
    "EFFICIENCYRIBBONS_ZONEFOG", 
    "EFFICIENCYRIBBONS_ZONERAIN", 
    "EFFICIENCYRIBBONS_ZONESANDSTORM", 
    "EFFICIENCYRIBBONS_ZONESMOKE", 
    "EFFICIENCYRIBBONS_ZONETORNADO", 
    "EPIC_PLAYERS_PANEL_STATE_HIDDEN_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_HIDDEN_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_HIDDEN_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_PLAYER_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_PLAYER_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_PLAYER_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_TANK_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_TANK_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_TANK_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_SHORT_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_SHORT_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_SHORT_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_TOGGLE_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_TOGGLE_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_TOGGLE_NOTE", 
    "FLAGNOTIFICATION_FLAGABSORBED", 
    "FLAGNOTIFICATION_FLAGCAPTURED", 
    "FLAGNOTIFICATION_FLAGDELIVERED", 
    "FLAGNOTIFICATION_FLAGINBASE", 
    "FLAGS_TIMER", 
    "FORTCONSUMABLES_TIMER_POSTFIX", 
    "GRILLE_STATUS_RELOAD", 
    "GRILLE_STATUS_SPEEDLIMIT", 
    "HELPSCREEN_HINT_DESCRIPTION", 
    "HELPSCREEN_HINT_PRESS", 
    "HELPSCREEN_MAPBOX_DESCRIPTION", 
    "HELPSCREEN_MAPBOX_PRESS", 
    "HELPSCREEN_PILLBOX_DESCRIPTION_ENTER", 
    "HELPSCREEN_PILLBOX_DESCRIPTION_EXITPILLBOX", 
    "HELPSCREEN_PILLBOX_DESCRIPTION_EXITSIEGE", 
    "HELPSCREEN_PILLBOX_NOBINDING", 
    "HELPSCREEN_PILLBOX_PRESS", 
    "HINT_NOBINDINGKEY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.chat_example

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.chat_shortcuts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.efficiencyribbons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.getRewardWindowBtnLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.getRewardWindowDescText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.getRewardWindowHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.getRewardWindowSubHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.siegeModeHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IShootingReactionsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "onDiscreteShotsDone"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IShootingReactionsView.onDiscreteShotsDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunInstallationSlot, isCurrentVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IShootingReactionsView"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ITwinGunView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "setDoubleBarrelMode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ITwinGunView.setDoubleBarrelMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ITwinGunView"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IVehicleTrackedMechanicsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "onTrackedMechanicsUpdate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IVehicleTrackedMechanicsView.onTrackedMechanicsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanics)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IVehicleTrackedMechanicsView"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.Iterable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Iterable", 
    "typing.Generic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.Iterable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.Iterable"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LowChargeShotPlugin__invalidateState", 
    "_clearParentState", 
    "_getViewUpdaters", 
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin._LowChargeShotPlugin__invalidateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin._clearParentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin._getViewUpdaters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin.onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin.onStateTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotReloadingState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALMOST_FINISHED", 
    "EMPTY", 
    "FULL_CHARGE", 
    "INITIAL_RELOAD", 
    "LOW_CHARGE", 
    "NONE", 
    "QUICK_RELOAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MS_IN_SECOND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.NET_TYPE_OVERRIDE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "AUXILIARY_ROCKET_LAUNCHER", 
    "DISABLED", 
    "PILLBOX_MODE", 
    "SIEGE_MODE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SERVER_TICK_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SHELL_QUANTITY_UNKNOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotIndicatorState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ACTIVE", 
    "ACTIVE_EMPTY_SHELL", 
    "EMPTY_SHELL", 
    "NOT_ACTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotIndicatorState._member_type_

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
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotIndicatorState"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_SPGShotResultIndicatorPlugin__cache", 
    "_SPGShotResultIndicatorPlugin__clear", 
    "_SPGShotResultIndicatorPlugin__currentFlyTimes", 
    "_SPGShotResultIndicatorPlugin__flyTimeIsActive", 
    "_SPGShotResultIndicatorPlugin__getState", 
    "_SPGShotResultIndicatorPlugin__isEnabled", 
    "_SPGShotResultIndicatorPlugin__onCrosshairViewChanged", 
    "_SPGShotResultIndicatorPlugin__onCurrentShellChanged", 
    "_SPGShotResultIndicatorPlugin__onSPGShotsIndicatorStateChanged", 
    "_SPGShotResultIndicatorPlugin__onSettingsChanged", 
    "_SPGShotResultIndicatorPlugin__onShellsUpdated", 
    "_SPGShotResultIndicatorPlugin__roundTime", 
    "_SPGShotResultIndicatorPlugin__setEnabled", 
    "_SPGShotResultIndicatorPlugin__updateUIIndicators", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__flyTimeIsActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotResult, shellState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__onCrosshairViewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__onCurrentShellChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__onSPGShotsIndicatorStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__onShellsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__roundTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flyTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__updateUIIndicators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ShellCalibrationPlugin__invalidateState", 
    "_clearParentState", 
    "_getViewUpdaters", 
    "onStatePrepared", 
    "onStateTransition"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin._ShellCalibrationPlugin__invalidateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin._clearParentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin._getViewUpdaters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin.onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotDonePlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getViewUpdaters", 
    "onDiscreteShotsDone"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin", 
    "gui.veh_mechanics.battle.updaters.shooting_updaters.IShootingReactionsView"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotDonePlugin._getViewUpdaters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotDonePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotDonePlugin.onDiscreteShotsDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunInstallationSlot, isCurrentVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotDonePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_SpeedometerWheeledTech__addSpedometer", 
    "_SpeedometerWheeledTech__burnoutLevelMax", 
    "_SpeedometerWheeledTech__burnoutWarningOn", 
    "_SpeedometerWheeledTech__cachedBurnoutLevel", 
    "_SpeedometerWheeledTech__changeBurnoutLevel", 
    "_SpeedometerWheeledTech__changeSpeedoType", 
    "_SpeedometerWheeledTech__destroyTimerShown", 
    "_SpeedometerWheeledTech__destroyTimersListener", 
    "_SpeedometerWheeledTech__getMaxSpeeds", 
    "_SpeedometerWheeledTech__onCrosshairViewChanged", 
    "_SpeedometerWheeledTech__onReplayTimeWarpStart", 
    "_SpeedometerWheeledTech__onSettingsChanged", 
    "_SpeedometerWheeledTech__onSpectatorModeChanged", 
    "_SpeedometerWheeledTech__onVehicleControlling", 
    "_SpeedometerWheeledTech__onVehicleStateUpdated", 
    "_SpeedometerWheeledTech__resetSpeedometer", 
    "_SpeedometerWheeledTech__setEngineDamageWarning", 
    "_SpeedometerWheeledTech__siegeState", 
    "_SpeedometerWheeledTech__stopEngineDamageWarning", 
    "_SpeedometerWheeledTech__updateBurnoutWarning", 
    "_SpeedometerWheeledTech__updateCurStateSpeedMode", 
    "_SpeedometerWheeledTech__updateCurrentBurnoutLevel", 
    "_SpeedometerWheeledTech__viewID", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__addSpedometer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__changeBurnoutLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, burnoutLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__changeSpeedoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, siegeState, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__destroyTimersListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__getMaxSpeeds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__onCrosshairViewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__onReplayTimeWarpStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__onSpectatorModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__resetSpeedometer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__setEngineDamageWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__stopEngineDamageWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__updateBurnoutWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vStateCtrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__updateCurStateSpeedMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vStateCtrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__updateCurrentBurnoutLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_StanceDancePlugin__update", 
    "_clearParentState", 
    "_getViewUpdaters", 
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin._StanceDancePlugin__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin._clearParentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin._getViewUpdaters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin.onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin.onStateTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_StationaryReloadingPlugin__update", 
    "_clearParentState", 
    "_getViewUpdaters", 
    "onStateObservation"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin._StationaryReloadingPlugin__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin._clearParentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin._getViewUpdaters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin.onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_TimeInterval__callbackID", 
    "_TimeInterval__interval", 
    "_TimeInterval__invoke", 
    "_TimeInterval__name", 
    "_TimeInterval__obj", 
    "isStarted", 
    "restart", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval._TimeInterval__invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval.restart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_TwinGunPlugin__getTwinGunMarkerState", 
    "_TwinGunPlugin__isAliveEnemyInFocus", 
    "_TwinGunPlugin__onMultiGunCollisionsUpdated", 
    "_TwinGunPlugin__onVehicleFeedbackReceived", 
    "_TwinGunPlugin__updateTwinGunMarkerState", 
    "_UNDEFINED_TARGET_ID", 
    "_clearParentState", 
    "_getViewUpdaters", 
    "setDoubleBarrelMode", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin", 
    "gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.ITwinGunView"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin._TwinGunPlugin__getTwinGunMarkerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin._TwinGunPlugin__isAliveEnemyInFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin._TwinGunPlugin__onMultiGunCollisionsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin._TwinGunPlugin__onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, entityID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin._TwinGunPlugin__updateTwinGunMarkerState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin._clearParentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin._getViewUpdaters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin.setDoubleBarrelMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_TwinGunUpdater__onActiveGunsUpdate", 
    "destroy", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater._TwinGunUpdater__onActiveGunsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater.onMechanicComponentCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater.onMechanicComponentReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VEHICLE_MISC_STATUS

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

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VEHICLE_VIEW_STATE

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

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "uniqueName"
  ], 
  "bases": [
    "items.vehicle_mechanics_types.VehicleMechanicKey"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicKey"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_VehicleMechanicPassengerUpdater__getVisibleByPassenger", 
    "_VehicleMechanicPassengerUpdater__onVehiclePassengerUpdate", 
    "_VehicleMechanicPassengerUpdater__updateMechanicView", 
    "finalize", 
    "initialize", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater", 
    "gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater._VehicleMechanicPassengerUpdater__getVisibleByPassenger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (passengerInfoWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater._VehicleMechanicPassengerUpdater__onVehiclePassengerUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater._VehicleMechanicPassengerUpdater__updateMechanicView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater.onMechanicComponentCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater.onMechanicComponentReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicStatesUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicStatesUpdater.onMechanicComponentCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicStatesUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicStatesUpdater.onMechanicComponentReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicStatesUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_VEHICLE_MECHANIC_PLUGINS_MAP", 
    "_VehicleMechanicsPlugin__addTrackedMechanics", 
    "_VehicleMechanicsPlugin__removeTrackedMechanics", 
    "_VehicleMechanicsPlugin__sessionProvider", 
    "_isPluginEnabled", 
    "fini", 
    "onTrackedMechanicsUpdate", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.shared.utils.plugins.PluginsCollection", 
    "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleTrackedMechanicsView"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin._VehicleMechanicsPlugin__addTrackedMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanics)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin._VehicleMechanicsPlugin__removeTrackedMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanics)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin._isPluginEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin.onTrackedMechanicsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanics)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_VehicleStatePlugin__healthPercent", 
    "_VehicleStatePlugin__isPlayerVehicle", 
    "_VehicleStatePlugin__maxHealth", 
    "_VehicleStatePlugin__onGunReloadBoost", 
    "_VehicleStatePlugin__onPostMortemSwitched", 
    "_VehicleStatePlugin__onVehicleControlling", 
    "_VehicleStatePlugin__onVehicleFeedbackReceived", 
    "_VehicleStatePlugin__playerInfo", 
    "_VehicleStatePlugin__setHealth", 
    "_VehicleStatePlugin__setPlayerInfo", 
    "_VehicleStatePlugin__updateVehicleInfo", 
    "_onVehicleStateUpdated", 
    "_setMaxHealth", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onGunReloadBoost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onPostMortemSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noRespawnPossible, respawnAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, _, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__setHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, health)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__setPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__updateVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._setMaxHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "finalize", 
    "initialize", 
    "onMechanicComponentsUpdate"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater", 
    "events_containers.common.containers.listener.ContainersListener", 
    "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher", 
    "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater.onMechanicComponentsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_AmmoSettings__sessionProvider", 
    "getBurstSize", 
    "getClipCapacity", 
    "getClipInterval", 
    "getState", 
    "hasAutoReload", 
    "hasAutoShoot", 
    "hasControllableReload", 
    "hasExtraShot", 
    "hasShellCalibration", 
    "isUnlimitedClip", 
    "reloadingType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.getBurstSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.getClipCapacity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.getClipInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, quantityInClip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.hasAutoReload

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.hasAutoShoot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.hasControllableReload

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.hasExtraShot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.hasShellCalibration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.isUnlimitedClip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.reloadingType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._CassetteSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getState"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._CassetteSettings.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, quantityInClip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._CassetteSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DEVICE_REPAIRED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

repaired

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_distance", 
    "_interval", 
    "_onCrosshairViewChanged", 
    "_update", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin._onCrosshairViewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoloaderBoostTicker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_setViewSnapshot", 
    "_stopTick", 
    "hideAnimation"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoloaderBoostTicker._setViewSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoloaderBoostTicker"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoloaderBoostTicker._stopTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoloaderBoostTicker"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoloaderBoostTicker.hideAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, withAnimation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoloaderBoostTicker"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_setViewSnapshot", 
    "_stopTick", 
    "setCritical", 
    "setShowTimer", 
    "setTimerRed"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker._setViewSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker._stopTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker.setCritical

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isCritical)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker.setShowTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, showTimer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker"
}

**Additional Topics:** Timers and Scheduling

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker.setTimerRed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTimerRed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker"
}

**Additional Topics:** Timers and Scheduling

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_PythonReloadTicker__getProgressInPercents", 
    "_setViewSnapshot", 
    "_stopTick", 
    "setReloadingBlocked", 
    "setShotAvailable"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker._PythonReloadTicker__getProgressInPercents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (timeLeft, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker._setViewSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker._stopTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker.setReloadingBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actualTime, baseTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker.setShotAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isShotAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "hideAutoLoadingBoost", 
    "setClipAutoLoading", 
    "setReloading", 
    "setShellLoading", 
    "showAutoLoadingBoost"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy.hideAutoLoadingBoost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, showAnimation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy.setClipAutoLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy.setReloading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isShotAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy.setShellLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actualTime, baseTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy.showAutoLoadingBoost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft, stateTotalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._TARGET_UPDATE_INTERVAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._VIEW_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 65, 
  "attribute_names": [
    "ACCURACY_GUN_ARCADE_MARKER_NAME", 
    "ACCURACY_GUN_MARKER_DEBUG_LINKAGE", 
    "ACCURACY_GUN_MARKER_LINKAGE", 
    "ACCURACY_GUN_SNIPER_MARKER_NAME", 
    "AIM_DAMAGE_STAGE_0", 
    "AIM_DAMAGE_STAGE_1", 
    "AIM_DAMAGE_STAGE_2", 
    "ARCADE_DUAL_ACC_GUN_MARKER_NAME", 
    "ARCADE_GUN_MARKER_NAME", 
    "ARTY_HIT_MARKER_LINKAGE", 
    "ARTY_HIT_MARKER_NAME", 
    "AUXILIARY_ROCKET_LAUNCHER_GUN_ARCADE_MARKER_NAME", 
    "AUXILIARY_ROCKET_LAUNCHER_GUN_MARKER_ARCADE_DEBUG_LINKAGE", 
    "AUXILIARY_ROCKET_LAUNCHER_GUN_MARKER_ARCADE_LINKAGE", 
    "AUXILIARY_ROCKET_LAUNCHER_GUN_MARKER_SNIPER_DEBUG_LINKAGE", 
    "AUXILIARY_ROCKET_LAUNCHER_GUN_MARKER_SNIPER_LINKAGE", 
    "AUXILIARY_ROCKET_LAUNCHER_GUN_SNIPER_MARKER_NAME", 
    "CHARGE_GUN_ARCADE_MARKER_NAME", 
    "CHARGE_GUN_MARKER_DEBUG_LINKAGE", 
    "CHARGE_GUN_MARKER_LINKAGE", 
    "CHARGE_GUN_SNIPER_MARKER_NAME", 
    "DEBUG_ACCURACY_GUN_ARCADE_MARKER_NAME", 
    "DEBUG_ACCURACY_GUN_SNIPER_MARKER_NAME", 
    "DEBUG_ARCADE_GUN_MARKER_NAME", 
    "DEBUG_AUXILIARY_ROCKET_LAUNCHER_GUN_ARCADE_MARKER_NAME", 
    "DEBUG_AUXILIARY_ROCKET_LAUNCHER_GUN_SNIPER_MARKER_NAME", 
    "DEBUG_CHARGE_GUN_ARCADE_MARKER_NAME", 
    "DEBUG_CHARGE_GUN_SNIPER_MARKER_NAME", 
    "DEBUG_DUAL_GUN_ARCADE_MARKER_NAME", 
    "DEBUG_DUAL_GUN_SNIPER_MARKER_NAME", 
    "DEBUG_LOW_CHARGE_SHOT_GUN_ARCADE_MARKER_NAME", 
    "DEBUG_LOW_CHARGE_SHOT_GUN_SNIPER_MARKER_NAME", 
    "DEBUG_SNIPER_GUN_MARKER_NAME", 
    "DEBUG_SPG_GUN_MARKER_NAME", 
    "DEBUG_TWIN_GUN_ARCADE_MARKER_NAME", 
    "DEBUG_TWIN_GUN_SNIPER_MARKER_NAME", 
    "DISPERSION_CIRCLE_RELOADING_TYPES", 
    "DUAL_GUN_ARCADE_MARKER_DEBUG_LINKAGE", 
    "DUAL_GUN_ARCADE_MARKER_LINKAGE", 
    "DUAL_GUN_ARCADE_MARKER_NAME", 
    "DUAL_GUN_SNIPER_MARKER_DEBUG_LINKAGE", 
    "DUAL_GUN_SNIPER_MARKER_LINKAGE", 
    "DUAL_GUN_SNIPER_MARKER_NAME", 
    "GUN_MARKER_DEBUG_LINKAGE", 
    "GUN_MARKER_LINKAGE", 
    "GUN_MARKER_SPG_DEBUG_LINKAGE", 
    "GUN_MARKER_SPG_LINKAGE", 
    "GUN_TAG_RELOADING_TYPES", 
    "GUN_TAG_SHOT_RESULT_TYPES", 
    "LOW_CHARGE_SHOT_GUN_ARCADE_MARKER_NAME", 
    "LOW_CHARGE_SHOT_GUN_MARKER_LINKAGE", 
    "LOW_CHARGE_SHOT_GUN_SNIPER_MARKER_NAME", 
    "PENETRATION_FX_LINKAGE", 
    "SNIPER_DUAL_ACC_GUN_MARKER_NAME", 
    "SNIPER_GUN_MARKER_NAME", 
    "SPG_GUN_MARKER_NAME", 
    "TWIN_GUN_ARCADE_MARKER_NAME", 
    "TWIN_GUN_MARKER_DEBUG_LINKAGE", 
    "TWIN_GUN_MARKER_LINKAGE", 
    "TWIN_GUN_SNIPER_MARKER_NAME", 
    "VIDEO_GUN_MARKER_NAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._makeSettingsVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingGetter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.chooseSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.createPlugins

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.hasVehicleDescrMechanic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotDonePlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotDonePlugin - **INHERITS** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IShootingReactionsView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotDonePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotDonePlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotDonePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotDonePlugin.onDiscreteShotsDone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin.onStateTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin._ShellCalibrationPlugin__invalidateState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin.onStatePrepared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunSoundEvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins - **IMPORTS** -> AvatarInputHandler.gun_marker_ctrl (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater - **INHERITS** -> gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater._DualAccuracyUpdater__onSetDualAccState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater.onMechanicComponentReleasing (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater.onMechanicComponentCatching (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onPostMortemSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onVehicleFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__setPlayerInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onGunReloadBoost (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._setMaxHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__updateVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__setHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin.onStateTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin.onStatePrepared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin._AuxiliaryRocketLauncherPlugin__updateAimingMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IDualAccuracyView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IDualAccuracyView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IDualAccuracyView.setDualAccuracyState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__onMultiGunCollisionsUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__updateDualGunMarkerState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__updateDualGunChargeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__getChargeMarkerState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__updateSiegeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin - **INHERITS** -> gui.shared.utils.plugins.PluginsCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin - **INHERITS** -> gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleTrackedMechanicsView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin._VehicleMechanicsPlugin__addTrackedMechanics (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin.onTrackedMechanicsUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin._VehicleMechanicsPlugin__removeTrackedMechanics (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin._isPluginEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IVehicleTrackedMechanicsView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IVehicleTrackedMechanicsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IVehicleTrackedMechanicsView.onTrackedMechanicsUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin._onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._CassetteSettings - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._CassetteSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._CassetteSettings.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotIndicatorState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotIndicatorState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotIndicatorState._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._AimDamagePlugin__updateAimDamageStage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._AimDamagePlugin__invalidateCurrentShell (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._AimDamagePlugin__collectDamageEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._AimDamagePlugin__invalidateDamageReferences (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._invalidateAimDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._AimDamagePlugin__onVehicleFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._AimDamagePlugin__invalidateAimDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._AimDamagePlugin__invalidateCurrentVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.efficiencyribbons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.getRewardWindowBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.chat_shortcuts (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.getRewardWindowHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.chat_example (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.getRewardWindowDescText (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.getRewardWindowSubHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.siegeModeHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin._updateTargetDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin._AimDistancePlugin__onVehicleFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin._updateGunMarkerDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin._AimDistancePlugin__stopTrack (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin._onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin._AimDistancePlugin__startTrack (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker.setCritical (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker.setShowTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker.setTimerRed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.NET_TYPE_OVERRIDE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__changeSpeedoType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__onSpectatorModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__updateBurnoutWarning (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__setEngineDamageWarning (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__addSpedometer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__destroyTimersListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__updateCurrentBurnoutLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__getMaxSpeeds (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__changeBurnoutLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__stopEngineDamageWarning (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__updateCurStateSpeedMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__onReplayTimeWarpStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__resetSpeedometer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval.isStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval._TimeInterval__invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval.restart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin - **INHERITS** -> gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin._playSound2D (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin._isHideAmmo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CameraTransitionPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CameraTransitionPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CameraTransitionPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CameraTransitionPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CameraTransitionPlugin._CameraTransitionPlugin__onSniperCameraTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CameraTransitionPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CameraTransitionPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotReloadingState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater - **INHERITS** -> gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater.finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater.initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater._CurrentShellDamageUpdater__getCurrentShellDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater._CurrentShellDamageUpdater__onCurrentShellDamageChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin - **INHERITS** -> gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.IDualAccuracyView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin.setDualAccuracyState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._VIEW_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin._StanceDancePlugin__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin.onStateTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin.onStateObservation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin.onStatePrepared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker.setReloadingBlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker._PythonReloadTicker__getProgressInPercents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker.setShotAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ITwinGunView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ITwinGunView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ITwinGunView.setDoubleBarrelMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoReloadingBoostStates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin.onStateTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin._BattleFuryPlugin__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin.onStateObservation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin.onStatePrepared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater - **INHERITS** -> gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater - **INHERITS** -> gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater._VehicleMechanicPassengerUpdater__onVehiclePassengerUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater.finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater._VehicleMechanicPassengerUpdater__getVisibleByPassenger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater._VehicleMechanicPassengerUpdater__updateMechanicView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater.onMechanicComponentCatching (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater.initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater.onMechanicComponentReleasing (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IShootingReactionsView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IShootingReactionsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IShootingReactionsView.onDiscreteShotsDone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicKey - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicStatesUpdater - **INHERITS** -> gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicStatesUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicStatesUpdater.onMechanicComponentReleasing (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicStatesUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicStatesUpdater.onMechanicComponentCatching (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin.onStateObservation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin._StationaryReloadingPlugin__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater - **INHERITS** -> gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater.onMechanicComponentReleasing (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater.onMechanicComponentCatching (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater._TwinGunUpdater__onActiveGunsUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin._AutoreloaderSurgePlugin__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin.onStateTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin.onStateObservation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin.onStatePrepared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.isUnlimitedClip (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.getClipInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.getClipCapacity (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.hasExtraShot (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.getBurstSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.hasShellCalibration (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.hasAutoShoot (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.hasControllableReload (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.reloadingType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.hasAutoReload (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy.showAutoLoadingBoost (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy.hideAutoLoadingBoost (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy.setReloading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy.setClipAutoLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy.setShellLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__flyTimeIsActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__setEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__onShellsUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__onCurrentShellChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__roundTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__onSPGShotsIndicatorStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__updateUIIndicators (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater - **INHERITS** -> gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater - **INHERITS** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater - **INHERITS** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater.onMechanicComponentsUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater.finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater.initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin.onStateTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin._AccuracyStacksPlugin__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin.onStatePrepared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin._LowChargeShotPlugin__invalidateState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin.onStateObservation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin.onStatePrepared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin.onStateTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin - **INHERITS** -> gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.ITwinGunView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin.setDoubleBarrelMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin._TwinGunPlugin__updateTwinGunMarkerState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin._TwinGunPlugin__onVehicleFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin._TwinGunPlugin__onMultiGunCollisionsUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin._TwinGunPlugin__getTwinGunMarkerState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin._TwinGunPlugin__isAliveEnemyInFocus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CROSSHAIR_VIEW_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.Iterable - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.Iterable - **INHERITS** -> typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.Iterable - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.Iterable._gorg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoloaderBoostTicker - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoloaderBoostTicker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoloaderBoostTicker._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoloaderBoostTicker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoloaderBoostTicker.hideAnimation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoloaderBoostTicker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoloaderBoostTicker._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AUTORELOADER_SURGE_STATE - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AUTORELOADER_SURGE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AUTORELOADER_SURGE_STATE._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy.showAutoLoadingBoost (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy.hideAutoLoadingBoost (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy.setReloading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy.setClipAutoLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy.setShellLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.deque - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.deque - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.deque.extend (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.deque - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.deque.appendleft (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.deque - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.deque.popleft (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.deque - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.deque.pop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.deque - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.deque.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.deque - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.deque.append (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.deque - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.deque.reverse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.deque - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.deque.count (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.deque - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.deque.rotate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.deque - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.deque.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.deque - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.deque.extendleft (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGAim - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DevShotResultIndicatorPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DevShotResultIndicatorPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DevShotResultIndicatorPlugin._getShotResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin._SiegeModePlugin__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin._SiegeModePlugin__getStaticNetOverride (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin._SiegeModePlugin__getNetSeparatorOverride (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin._SiegeModePlugin__getSiegeEnabledNetOverride (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin._SiegeModePlugin__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin._SiegeModePlugin__updateView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin._SiegeModePlugin__hasStaticNetOverride (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AIM - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin - **INHERITS** -> gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.IMechanicPassengerView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin._ReticlePillboxPlugin__invalidateState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin.setVisibleForPassenger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin.onStateTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin._ReticlePillboxPlugin__getPillboxSiegeNetType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin._ReticlePillboxPlugin__getNetVisibleMask (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin.onStatePrepared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin._ReticlePillboxPlugin__updateView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer._startTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer._tick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IntEnum - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IntEnum._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.Dict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.Dict._gorg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins - **EXPOSES_RUNTIME_INSTANCE** -> ReplayEvents._ReplayEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin._ChargePlugin__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin.onStateTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin.onStateTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin.onStatePrepared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin._ChargeableBurstPlugin__invalidateState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin._ChargeableBurstPlugin__onShellsUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin._ChargeableBurstPlugin__onCurrentShellChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin.onStateTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin._ChargeableBurstPlugin__onCurrentShellReset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin.onStateObservation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin.onStatePrepared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin._ChargeableBurstPlugin__invalidateChargeableBurstMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.Type - **INHERITS** -> typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.Type - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.Type._gorg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DUAL_GUN_MARKER_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins - **IMPORTS** -> gui.battle_control.controllers.crosshair_proxy (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin._MutableDamagePlugin__onVehicleFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin._MutableDamagePlugin__startTrack (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin._MutableDamagePlugin__stopTrack (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin._MutableDamagePlugin__isShotWithMutableDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin._MutableDamagePlugin__updateDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin._onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin._MutableDamagePlugin__invalidateCurrentShell (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.takewhile - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.takewhile - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.takewhile.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin.setAllMarkersActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin.parentObj (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CROSSHAIR_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy.showAutoLoadingBoost (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy.hideAutoLoadingBoost (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy.setReloading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy.setClipAutoLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy.setShellLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._FET - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData.shotIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData.shellTypeName (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData.state (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData.shotResult (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__notifyAutoLoader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__autoReloadFirstShellCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onGunReloadCleared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__isGunAutoReloadTimerCritical (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onGunAutoReloadBoostUpd (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onGunReloadTimeSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onPredictedGunReloadTimeSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onGunAutoReloadTimeSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__setReloadingState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onCurrentShellChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onShellChangeTimeUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onShellsUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__reCalcFirstShellAutoReload (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__setup (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__setupGuiSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onCurrentShellReset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onGunSettingsSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onReplayPaused (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__isGunAutoReloadTimerOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultEnum - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultEnum - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultEnum._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._SIEGE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._SIEGE_STATE.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._SIEGE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._SIEGE_STATE.getMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._SIEGE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._SIEGE_STATE.toString (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin - **INHERITS** -> gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.IMechanicPassengerView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin._PropellantGunPlugin__updateView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin._PropellantGunPlugin__invalidateState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin.onStateObservation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin.setVisibleForPassenger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin.onCurrentShellDamageChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin.onStatePrepared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins - **IMPORTS** -> math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AUTOLOADERBOOSTVIEWSTATES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.defaultdict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.defaultdict.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GameEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.List - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.List._gorg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CLIP_RELOADING_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SettingsPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SettingsPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SettingsPlugin._SettingsPlugin__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SettingsPlugin._getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SettingsPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SHELL_SET_RESULT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GRAPHICS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GRAPHICS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GRAPHICS.getColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GRAPHICS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GRAPHICS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GRAPHICS.getScreenConstants (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicPassengerView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicPassengerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicPassengerView.setVisibleForPassenger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.STATIONARY_RELOAD_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.STATIONARY_RELOAD_STATE.toString (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShootingReactionsUpdater - **INHERITS** -> gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShootingReactionsUpdater - **INHERITS** -> gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShootingReactionsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShootingReactionsUpdater._ShootingReactionsUpdater__onDiscreteShotsDone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShootingReactionsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShootingReactionsUpdater.finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShootingReactionsUpdater - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShootingReactionsUpdater.initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ENTITY_IN_FOCUS_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin._EventBusPlugin__setInvisibleFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin._EventBusPlugin__updateVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin._EventBusPlugin__handleGUIVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin._EventBusPlugin__handleCrosshairVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin.InvisibleFlags (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin._EventBusPlugin__handleCrosshairView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.OverheatStacksPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.OverheatStacksPlugin - **INHERITS** -> gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.IMechanicPassengerView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.OverheatStacksPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.OverheatStacksPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.OverheatStacksPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.OverheatStacksPlugin.setVisibleForPassenger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.OverheatStacksPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.OverheatStacksPlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker.startAnimation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker._hideView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker._showView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection - **INHERITS** -> gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection.addPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection.getPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection._invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection.removePlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicStatesListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicStatesListenerLogic.onStateTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicStatesListenerLogic.onStateObservation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicStatesListenerLogic.onStatePrepared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicStatesListenerLogic.onStateTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonShellInGunTicker - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonShellInGunTicker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonShellInGunTicker._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonShellInGunTicker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonShellInGunTicker._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin._CorePlugin__onCrosshairScaleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin._CorePlugin__onCrosshairPositionChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin._CorePlugin__onCrosshairSizeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin._CorePlugin__onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin._CorePlugin__setup (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin._CorePlugin__onCrosshairZoomFactorChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._getShotResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._ShotResultIndicatorPlugin__onGunMarkerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._ShotResultIndicatorPlugin__onTeamChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._ShotResultIndicatorPlugin__setEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._ShotResultIndicatorPlugin__setMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._ShotResultIndicatorPlugin__onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._ShotResultIndicatorPlugin__setColors (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._getShotResolverResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._ShotResultIndicatorPlugin__onVehicleFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._ShotResultIndicatorPlugin__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin._GunMarkersInvalidatePlugin__getVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin._GunMarkersInvalidatePlugin__onGunMarkersSetChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin._GunMarkersInvalidatePlugin__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin._GunMarkersInvalidatePlugin__setup (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin._GunMarkersInvalidatePlugin__onGunSettingsSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ViewUpdatersCollection - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ViewUpdatersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ViewUpdatersCollection.finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ViewUpdatersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ViewUpdatersCollection.initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ViewUpdatersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ViewUpdatersCollection.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ContainersListener - **INHERITS** -> events_handler.EventsHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ContainersListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ContainersListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ContainersListener.subscribeTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ContainersListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin.onStateTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin._TemperatureHeatingZonesPlugin__invalidateState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin.onStatePrepared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin._ArtyCameraDistancePlugin__simpleUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin._ArtyCameraDistancePlugin__updateCameraDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin._ArtyCameraDistancePlugin__updateWithAutoChangeMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin._onCrosshairViewChanged (Runtime class dictionary)