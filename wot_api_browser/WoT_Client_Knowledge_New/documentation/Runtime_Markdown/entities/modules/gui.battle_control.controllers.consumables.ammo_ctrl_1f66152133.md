# gui.battle_control.controllers.consumables.ammo_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.consumables.ammo_ctrl
- **Objects:** 339
- **Updated:** 2026-12-02 11:04:01

## Objects

### gui.battle_control.controllers.consumables.ammo_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 81, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "AUTOLOADERBOOSTVIEWSTATES", 
    "AmmoController", 
    "AmmoReplayPlayer", 
    "AmmoReplayRecorder", 
    "AmmoShootPossibility", 
    "AmmoStatesROCollection", 
    "AmmoStatesRWCollection", 
    "AutoReloadingBoostStates", 
    "BATTLE_CTRL_ID", 
    "BONUS_CAPS", 
    "BigWorld", 
    "CANT_SHOOT_ERROR", 
    "CANT_SHOOT_PRIORITIES", 
    "CONST_CONTAINER", 
    "CommandMapping", 
    "Event", 
    "ExtraShotClipStates", 
    "IAmmoListener", 
    "IBattleSessionProvider", 
    "IGunReloadingSnapshot", 
    "IGunReloadingState", 
    "KPI", 
    "LOG_CODEPOINT_WARNING", 
    "LOG_ERROR", 
    "MethodsRules", 
    "ReloadEffectStrategy", 
    "ReloadRestriction", 
    "ReloadingTimeSnapshot", 
    "ReloadingTimeState", 
    "ReprInjector", 
    "SHELL_QUANTITY_UNKNOWN", 
    "SHELL_SET_RESULT", 
    "STATIONARY_RELOAD_STATE", 
    "StationaryReloadAmmoState", 
    "VEHICLE_SETTING", 
    "VehicleBuilder", 
    "VehicleMechanicKeys", 
    "ViewComponentsController", 
    "_AutoReloadingBoostStateCtrl", 
    "_AutoShootsCtrl", 
    "_BurstSettings", 
    "_ClipSettings", 
    "_DEFAULT_GUN_SETTINGS", 
    "_DUPLET_SHELLS_AMOUNT", 
    "_DualGunShellChangeTime", 
    "_GunSettings", 
    "_HUNDRED_PERCENT", 
    "_IGNORED_RELOADING_TIME", 
    "_TIME_CORRECTION_THRESHOLD", 
    "_logger", 
    "absolute_import", 
    "aggregateKpi", 
    "avatar_getter", 
    "cached_property", 
    "ceil", 
    "defaultdict", 
    "dependency", 
    "division", 
    "fabs", 
    "first", 
    "getExtraReloadTime", 
    "getMechanicFromMechanicsParams", 
    "isMechanicInMechanicsParams", 
    "kpiFromCrewSkills", 
    "logging", 
    "math_utils", 
    "namedtuple", 
    "round_py2_style_int", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "viewvalues", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ARENA_PERIOD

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AUTOLOADERBOOSTVIEWSTATES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CHARGED", 
    "INVISIBLE", 
    "RECHARGE", 
    "WAITING_TO_START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic, Crew and Skills

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 82, 
  "attribute_names": [
    "_AmmoController__canChangeShell", 
    "_AmmoController__collectAmmoStates", 
    "_AmmoController__computePredictedReloadingTime", 
    "_AmmoController__getFirstAvailableShell", 
    "_AmmoController__getPredictedLoadShells", 
    "_AmmoController__getPredictedNextShells", 
    "_AmmoController__getPredictedPartiallyReloadingTime", 
    "_AmmoController__guiSessionProvider", 
    "_AmmoController__isBattlePeriod", 
    "_AmmoController__isClipResetAvailable", 
    "_AmmoController__isInfiniteShell", 
    "_AmmoController__notifyAboutAutoReloadTimeChanges", 
    "_AmmoController__onCurrentShellChanged", 
    "_AmmoController__onNextShellChanged", 
    "_AmmoController__shotFail", 
    "_AmmoController__updateAmmoStates", 
    "_AmmoController__updatePartiallyReloadingState", 
    "_AmmoController__updateStationaryReloadingState", 
    "ammoStatesInfo", 
    "canQuickShellChange", 
    "canShoot", 
    "changeSetting", 
    "clear", 
    "clearAmmo", 
    "getAllShellsQuantityLeft", 
    "getClipPercentLeft", 
    "getControllerID", 
    "getCurrentShellCD", 
    "getCurrentShells", 
    "getDualGunShellChangeTime", 
    "getGunReloadingState", 
    "getGunSettings", 
    "getIntuitionReloadInProcess", 
    "getNextSettingCode", 
    "getNextShellCD", 
    "getOrderedShellsLayout", 
    "getPartiallyReloadingClipState", 
    "getPredictedState", 
    "getQuickShellChangeTimes", 
    "getRelloadEffect", 
    "getShellChangeTime", 
    "getShells", 
    "getShellsLayout", 
    "getShellsOrderIter", 
    "getShellsQuantityLeft", 
    "getSpecialReloadMessage", 
    "getStationaryReloadState", 
    "handleAmmoChoice", 
    "hasPreselectedShell", 
    "isGunReloading", 
    "isShootPossible", 
    "postBattle", 
    "preprocessGunReloadTime", 
    "preprocessStationaryGunReloadTime", 
    "refreshGunReloading", 
    "reloadClip", 
    "resetShellsSettings", 
    "setClipReloadTime", 
    "setCurrentShellCD", 
    "setDualGunQuickChangeReady", 
    "setDualGunShellChangeTime", 
    "setGunReloadTime", 
    "setGunSettings", 
    "setNextShellCD", 
    "setQuickChangerFactor", 
    "setServerGunReloadTime", 
    "setShells", 
    "setViewComponents", 
    "shellInAmmo", 
    "startControl", 
    "stopControl", 
    "triggerReloadEffect", 
    "updateAmmoStates", 
    "updateForNewSetup", 
    "updateShellChangeTime", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "gui.shared.utils.MethodsRules.MethodsRules", 
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__canChangeShell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__collectAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__computePredictedReloadingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__getFirstAvailableShell

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__getPredictedLoadShells

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__getPredictedNextShells

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__getPredictedPartiallyReloadingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotsAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__isBattlePeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__isClipResetAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__isInfiniteShell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__notifyAboutAutoReloadTimeChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSlowed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__onCurrentShellChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__onNextShellChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__shotFail

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__updateAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__updatePartiallyReloadingState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__updateStationaryReloadingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevAmmoStatesInfo, newAmmoStatesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.ammoStatesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.canQuickShellChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.canShoot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.changeSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.clearAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getAllShellsQuantityLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getClipPercentLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getCurrentShellCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getCurrentShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getDualGunShellChangeTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getGunReloadingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Turrets and Guns

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getGunSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Resources and Configuration

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getIntuitionReloadInProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Platform and System Integration

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getNextSettingCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getNextShellCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getOrderedShellsLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getPartiallyReloadingClipState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getPredictedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getQuickShellChangeTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getRelloadEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Visual Effects, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getShellChangeTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getShellsLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getShellsOrderIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getShellsQuantityLeft

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getSpecialReloadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getStationaryReloadState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.handleAmmoChoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.hasPreselectedShell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.isGunReloading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Turrets and Guns

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.isShootPossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.postBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.preprocessGunReloadTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft, baseTime, ammoStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Platform and System Integration

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.preprocessStationaryGunReloadTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft, baseTime, ammoStates, ammoState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Platform and System Integration

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.refreshGunReloading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Turrets and Guns

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.reloadClip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.resetShellsSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentShellCD, nextShellCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setClipReloadTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setCurrentShellCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setDualGunQuickChangeReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ready)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setDualGunShellChangeTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, left, right, activeIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setGunReloadTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Turrets and Guns

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setGunSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Resources and Configuration

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setNextShellCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setQuickChangerFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive, factor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setServerGunReloadTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Client-Server Communication, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.shellInAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.triggerReloadEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Visual Effects, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.updateAmmoStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.updateForNewSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, vehicleDescr, shells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.updateShellChangeTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_AmmoReplayPlayer__onAmmoSettingChanged", 
    "_AmmoReplayPlayer__replayCtrl", 
    "changeSetting", 
    "clear"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayPlayer._AmmoReplayPlayer__onAmmoSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayPlayer"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayPlayer.changeSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayPlayer"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayPlayer.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayPlayer"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayRecorder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_AmmoReplayRecorder__changeRecord", 
    "_AmmoReplayRecorder__timeRecord", 
    "changeSetting", 
    "clear", 
    "setGunReloadTime"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController"
  ]
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayRecorder.changeSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayRecorder"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayRecorder.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayRecorder"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayRecorder.setGunReloadTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayRecorder"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoShootPossibility

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ALLOWED", 
    "DENIED", 
    "NOT_DEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoShootPossibility._member_type_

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
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoShootPossibility"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Localization and Text

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ammoStates", 
    "canChangeVehicleSetting", 
    "canShootValidation", 
    "chargeableBurstAmmoState", 
    "extraShotReloadState", 
    "getAmmoMode", 
    "getShellReloadTimes", 
    "getShootPossibility", 
    "getShotsAmount", 
    "getSpecialReloadMessage", 
    "isReloadingBlocked", 
    "stationaryReloadAmmoState", 
    "temperatureGunAmmoState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.ammoStates

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.canChangeVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.canShootValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, defaultError)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Security and Validation

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.chargeableBurstAmmoState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.extraShotReloadState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Battle Modes and Scenarios, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.getShellReloadTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currShell, shellChangeTime, shells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.getShootPossibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentShells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.getShotsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.getSpecialReloadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.isReloadingBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.stationaryReloadAmmoState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.temperatureGunAmmoState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ammoStates", 
    "clear", 
    "getReadOnlyCopy", 
    "setAmmoStates"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection.ammoStates

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection.getReadOnlyCopy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection.setAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.AutoReloadingBoostStates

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

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 80, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 195, 
  "attribute_names": [
    "ACHIEVEMENT_CONDITIONS_EXT", 
    "ADDITIONAL_XP_POSTBATTLE", 
    "AFL_ENABLED", 
    "AI_ONLY_VICTORY", 
    "ALLY_STUN_PENALTY", 
    "ALLY_STUN_TEAM_KILL", 
    "ALLY_TEAM_KILL", 
    "ALL_TRACERS_VISIBLE", 
    "ANONYMIZER", 
    "ANONYMIZER_ENEMY_TEAM", 
    "ARENA_COMMANDS", 
    "ARENA_INFO", 
    "AUTOSHOOT_RELAXATION", 
    "AVATAR_QUESTS", 
    "BALANCE_BATTLE_MODIFIERS", 
    "BATTLEROYALE", 
    "BATTLE_NOTIFIER", 
    "BECOME_AN_OBSERVER_AFTER_DEATH", 
    "BOOSTERS", 
    "CLAN_BOOSTERS", 
    "COMMENDATIONS_LIVE_TAGS", 
    "COMMENDATIONS_MESSAGES", 
    "COMMON_CHAT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CONE_VISIBILITY", 
    "CREDITS", 
    "CREW_IMMUNE_TO_DAMAGE", 
    "CREW_XP", 
    "CUSTOMIZATION_PROGRESSION", 
    "CUSTOM_ALLY_DAMAGE_EFFECT", 
    "CYBERSPORT_RATING", 
    "DAILY_MULTIPLIED_XP", 
    "DAILY_QUESTS", 
    "DAMAGE_VEHICLE", 
    "DEATHZONES", 
    "DEATH_ZONES", 
    "DESTRUCTIBLE_ENTITIES", 
    "DETAILED_XP", 
    "DISABLE_ARENA_REUSE", 
    "DISABLE_ARTY_AIMING_MODE", 
    "DISABLE_AUTO_AIM", 
    "DISABLE_DEFAULT_SIXTH_SENSE", 
    "DISABLE_SNIPER_AIMING_MODE", 
    "DISABLE_TURRET_DETACH", 
    "DISABLE_VISUAL_SCRIPT", 
    "DOG_TAG", 
    "DONT_SHOW_BATTLE_RESULTS_IMMEDIATELY", 
    "DOSSIER_15X15", 
    "DOSSIER_30X30", 
    "DOSSIER_7X7", 
    "DOSSIER_ACHIEVEMENTS", 
    "DOSSIER_ACHIEVEMENTS_15X15", 
    "DOSSIER_ACHIEVEMENTS_7X7", 
    "DOSSIER_ACHIEVEMENTS_EPIC_BATTLE", 
    "DOSSIER_ACHIEVEMENTS_FALLOUT", 
    "DOSSIER_ACHIEVEMENTS_RANKED15X15", 
    "DOSSIER_ACHIEVEMENTS_RATED7X7", 
    "DOSSIER_ACHIEVEMENTS_SORTIE", 
    "DOSSIER_CLAN", 
    "DOSSIER_EPIC_BATTLE", 
    "DOSSIER_FALLOUT", 
    "DOSSIER_FORT_BATTLE", 
    "DOSSIER_GLOBAL_MAP", 
    "DOSSIER_KILL_LIST", 
    "DOSSIER_MARKS_ON_GUN", 
    "DOSSIER_MARK_OF_MASTERY", 
    "DOSSIER_MAX15X15", 
    "DOSSIER_MAX30X30", 
    "DOSSIER_MAX7X7", 
    "DOSSIER_MAXFALLOUT", 
    "DOSSIER_MAXFORTBATTLE", 
    "DOSSIER_MAXRANKED", 
    "DOSSIER_MAXRATED7X7", 
    "DOSSIER_MAXSORTIE", 
    "DOSSIER_MAX_EPIC_BATTLE", 
    "DOSSIER_RANKED", 
    "DOSSIER_RATED7X7", 
    "DOSSIER_SORTIE", 
    "DOSSIER_TOTAL", 
    "DYN_SQUADS", 
    "EPIC", 
    "EVENT_BOOSTERS", 
    "EXTENDED_SPG_MECHANICS", 
    "EXTERNAL_WINNER_PROCESSOR", 
    "FAIRPLAY", 
    "FLAG_MECHANICS", 
    "FOLLOW_WINNER", 
    "FORCE_AI", 
    "FORCE_DROWN", 
    "FORT_BATTLE", 
    "FREE_AMMO", 
    "FREE_BATTLE_RESOURCES", 
    "FREE_XP", 
    "GRINCH", 
    "HEALTH_BROADCAST", 
    "HIGHLIGHT_BOTS_AS_PLAYERS_IN_BC", 
    "HOLIDAY_OPS_BONUSES", 
    "INFINITE_AMMO", 
    "INTERACTIVE_STATS", 
    "IN_BATTLE_UPGRADES", 
    "IN_BATTLE_XP", 
    "LASER_SIGHT", 
    "LAST_STAND", 
    "LIFT_OVER", 
    "LOG_ALL_VEHICLES", 
    "LOOT", 
    "LOOT_DROP", 
    "MAPBOX", 
    "MATCHMAKER_STATS", 
    "META", 
    "MULTITEAMS", 
    "NOVICE_STATS", 
    "NO_ALLY_DAMAGE", 
    "NO_ART_PREPARATION", 
    "NO_EMPTY_VITAL_HISTORY", 
    "NO_PREBATTLE_MARKERS", 
    "NO_PREFAB_EFFECTS", 
    "NO_RECONNECT", 
    "NO_REMOVE_RENTED_STYLE", 
    "OBSERVER_INFO", 
    "OBSERVER_SEES_ALL", 
    "OVERRIDE_BONUS_CAPS", 
    "OVERTIME_MECHANIC", 
    "PET_SYSTEM_BONUSES", 
    "PIGGY_BANK_CREDITS", 
    "PIGGY_BANK_FREE_XP", 
    "PLAYER_RANK_MECHANICS", 
    "PLAYER_SATISFACTION_RATING", 
    "POINTS_OF_INTEREST", 
    "PREM_CREDITS", 
    "PREM_DYN_CURRENCIES", 
    "PREM_QUESTS", 
    "PREM_SQUAD_CREDITS", 
    "PREM_TMEN_XP", 
    "PREM_VEHICLE", 
    "PREM_XP", 
    "PRESTIGE_SYSTEM", 
    "PRESTIGE_SYSTEM_HUD", 
    "PRE_BATTLE_HIGHLIGHTS", 
    "PROTECTION_ZONE", 
    "QUESTS", 
    "RADAR", 
    "RAGE_MECHANICS", 
    "RANKED", 
    "RANSOM_IN", 
    "RANSOM_OUT", 
    "RECOVERY_MECHANIC", 
    "REFSYSTEM_20_BONUS", 
    "REF_SYSTEM_BONUS", 
    "RENT_BATTLES_COUNTED", 
    "REPAIR_MECHANICS", 
    "RESOURCE_POINTS", 
    "RESPAWN", 
    "RESULTS", 
    "REWARD_FOR_ACHIEVEMENT", 
    "RIGGED_BATTLE_PENALTY", 
    "ROLE_SYSTEM", 
    "RTS_COMPONENT", 
    "SAFE_TO_LEAVE", 
    "SECTOR_MECHANICS", 
    "SERVER_REPLAY", 
    "SPAM_PROTECTION", 
    "SPAWN_KEY_POINTS", 
    "SQUADS", 
    "SQUAD_MULTITEAMS", 
    "SQUAD_XP", 
    "STAT_TRACKERS_STATS", 
    "STEP_REPAIR_MECHANIC", 
    "SUPPORT_AI", 
    "SWITCH_SETUPS", 
    "TEAM_HEALTH_BAR", 
    "TKILL_RATING", 
    "TRIGGERS", 
    "VEHICLES_AREA_MARKER", 
    "VEHICLES_SPAWN_LIST_STORAGE", 
    "VEHICLE_IN_BATTLE_SELECTION", 
    "VEHICLE_NO_DAMAGE_FROM_STATICS", 
    "VEHICLE_REMOVAL", 
    "VICTORY_DEFEAT_MESSAGE", 
    "VISION_OVERRIDE", 
    "VPP_MODIFICATIONS", 
    "W2GT", 
    "WIN_POINTS_MECHANICS", 
    "WOT_PLUS_PRO_BOOST", 
    "XP", 
    "_ARENA_BONUS_TYPE_CAPS__RULES", 
    "_typeToCaps", 
    "check", 
    "checkAll", 
    "checkAny", 
    "get", 
    "init"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.CANT_SHOOT_ERROR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CHARGE_SHOT_BLOCKING", 
    "EMPTY_AUTO_CLIP", 
    "EMPTY_CLIP", 
    "GUN_OVERHEATED", 
    "LOW_CHARGE_SHOT_BLOCKING", 
    "NO_AMMO", 
    "RELOADING", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ExtraShotClipStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "EXTRA_FULL_RELOAD", 
    "FULL_RELOAD_WITH_EXTRA_TIME", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "handleAmmoKey", 
    "isActive", 
    "setCurrentShellCD", 
    "setNextShellCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener.handleAmmoKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener.setCurrentShellCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, Events and Handlers

### gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener.setNextShellCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, Events and Handlers

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider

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

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Damage and Destruction, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Social Features and Communication

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Controls and Input

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Security and Validation

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Client-Server Communication, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Damage and Destruction, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Visual Effects, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "getActualValue", 
    "getBaseValue", 
    "isReloading", 
    "isReloadingFinished"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Turrets and Guns

### gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Turrets and Guns

### gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot.getActualValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Turrets and Guns

### gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot.getBaseValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Turrets and Guns

### gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot.isReloading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Turrets and Guns

### gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot.isReloadingFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Turrets and Guns

### gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getSnapshot", 
    "startPredictedReloading", 
    "stopPredicateReloading"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Turrets and Guns

### gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState.getSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Turrets and Guns

### gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState.startPredictedReloading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, usePrediction, gunSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Turrets and Guns

### gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState.stopPredicateReloading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Turrets and Guns

### gui.battle_control.controllers.consumables.ammo_ctrl.KPI

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "Name", 
    "Type", 
    "_KPI__isDebuff", 
    "_KPI__isSituational", 
    "_KPI__name", 
    "_KPI__specValue", 
    "_KPI__type", 
    "_KPI__value", 
    "_KPI__vehicleTypes", 
    "getDescriptionR", 
    "getLongDescriptionR", 
    "isDebuff", 
    "isPositive", 
    "name", 
    "situational", 
    "specValue", 
    "type", 
    "value", 
    "vehicleTypes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.KPI.Name

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.KPI"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.KPI.Type

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.KPI"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.KPI.getDescriptionR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.KPI"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.KPI.getLongDescriptionR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.KPI"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.KPI.isDebuff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.KPI"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.KPI.isPositive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.KPI"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.KPI.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.KPI"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.KPI.situational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.KPI"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.KPI.specValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.KPI"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.KPI.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.KPI"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.KPI.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.KPI"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.KPI.vehicleTypes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.KPI"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### gui.battle_control.controllers.consumables.ammo_ctrl.LOG_CODEPOINT_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*kargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.consumables.ammo_ctrl.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "clear", 
    "delay", 
    "delayable", 
    "isDelayerProcessed", 
    "isSkipable", 
    "processDelayer", 
    "skip", 
    "skipListenerNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.delay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName, notification, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Timers and Scheduling

### gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.delayable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Timers and Scheduling

### gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.isDelayerProcessed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Platform and System Integration

### gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.isSkipable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.processDelayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Platform and System Integration

### gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.skip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.skipListenerNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wrapper)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_ReloadEffectStrategy__currentReloadEffect", 
    "_ReloadEffectStrategy__gunReloadEffect", 
    "_ReloadEffectStrategy__intuitionReloadEffect", 
    "_ReloadEffectStrategy__reloadInProgress", 
    "_ReloadEffectStrategy__reloadStartEffect", 
    "_ReloadEffectStrategy__sessionProvider", 
    "getGunReloadType", 
    "getRelloadEffect", 
    "onAmmoStatesInfoUpdate", 
    "onClipLoad", 
    "reloadEnd", 
    "shotFail", 
    "start", 
    "stop", 
    "updateReloadTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Visual Effects, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy._ReloadEffectStrategy__reloadStartEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Visual Effects, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.getGunReloadType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Visual Effects, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.getRelloadEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Visual Effects, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.onAmmoStatesInfoUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStatesInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Visual Effects, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.onClipLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft, shellsInClip, lastShell, canBeFull)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Visual Effects, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.reloadEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Visual Effects, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.shotFail

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Visual Effects, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Visual Effects, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Visual Effects, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.updateReloadTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft, shellCount, lastShell, canBeFull)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Visual Effects, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadRestriction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CYCLE_RELOAD", 
    "NON_CYCLIC_TAGS", 
    "OTHER_RELOAD", 
    "getBy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadRestriction.getBy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehTypeDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadRestriction"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_ReloadingTimeSnapshot__getTimePassedFrom", 
    "_actualTime", 
    "_baseTime", 
    "_isReloadingBlocked", 
    "_startTime", 
    "_updateTime", 
    "_waitReloadingStartResponse", 
    "clear", 
    "getActualValue", 
    "getBaseValue", 
    "getTimeLeft", 
    "getTimePassed", 
    "isReloading", 
    "isReloadingBlocked", 
    "isReloadingFinished"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot._ReloadingTimeSnapshot__getTimePassedFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, specifiedTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.getActualValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.getBaseValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.getTimePassed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.isReloading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.isReloadingBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.isReloadingFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getSnapshot", 
    "setReloadingBlock", 
    "setTimes", 
    "startPredictedReloading", 
    "stopPredicateReloading"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot", 
    "gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState.getSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState.setReloadingBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isReloadingBlocked)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState.setTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actualTime, baseTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState.startPredictedReloading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, usePrediction, gunSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState.stopPredicateReloading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.SHELL_QUANTITY_UNKNOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.SHELL_SET_RESULT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ADDED", 
    "CASSETTE_RELOAD", 
    "CURRENT", 
    "UNDEFINED", 
    "UPDATED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.STATIONARY_RELOAD_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "FINISHING", 
    "FIXING_GUN", 
    "IDLE", 
    "PREPARING", 
    "RELOADING", 
    "TO_RELOADING_STATES", 
    "TRANSITION_STATES", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.STATIONARY_RELOAD_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.STATIONARY_RELOAD_STATE"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_StationaryReloadAmmoState__sessionProvider", 
    "fromComponentStatus", 
    "getShootPossibility", 
    "getSpecialReloadMessage", 
    "isReloadingBlocked", 
    "stationaryBaseTime", 
    "stationaryReloadState", 
    "stationaryTimeLeft"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic

### gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState.getShootPossibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState.getSpecialReloadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState.isReloadingBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState.stationaryBaseTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState.stationaryReloadState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState.stationaryTimeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.VEHICLE_SETTING

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ACTIVATE_EQUIPMENT", 
    "AUTOROTATION_ENABLED", 
    "CURRENT_SHELLS", 
    "NEXT_SHELLS", 
    "RELOAD_PARTIAL_CLIP", 
    "RESET_FULL_CLIP", 
    "SIEGE_MODE_ENABLED"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_VehicleBuilder__assertNotSet", 
    "_VehicleBuilder__getUnpackedPostProgressionActionCDs", 
    "_VehicleBuilder__itemsFactory", 
    "_VehicleBuilder__setExtData", 
    "_VehicleBuilder__setInvData", 
    "_VehicleBuilder__updateInvData", 
    "getResult", 
    "setAmmunitionSetups", 
    "setCrew", 
    "setModifiers", 
    "setPostProgressionState", 
    "setRoleSlot", 
    "setSettings", 
    "setShells", 
    "setStrCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder._VehicleBuilder__assertNotSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (target, keys)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder._VehicleBuilder__getUnpackedPostProgressionActionCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, packedCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Progression and Economy

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder._VehicleBuilder__setExtData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Localization and Text

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder._VehicleBuilder__setInvData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder._VehicleBuilder__updateInvData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.getResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setAmmunitionSetups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehSetups, setupIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crewCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Crew and Skills, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setPostProgressionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehPostProgression, disabledSwitchGroupIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Progression and Economy

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setRoleSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Resources and Configuration

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, strCD, vehSetups)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setStrCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, strCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### gui.battle_control.controllers.consumables.ammo_ctrl.VehicleMechanicKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Vehicles

### gui.battle_control.controllers.consumables.ammo_ctrl.ViewComponentsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_viewComponents", 
    "clearViewComponents", 
    "setViewComponents"
  ], 
  "bases": [
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_control.controllers.consumables.ammo_ctrl.ViewComponentsController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ViewComponentsController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_control.controllers.consumables.ammo_ctrl.ViewComponentsController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.ViewComponentsController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_AutoReloadingBoostStateCtrl__cancelCallback", 
    "_AutoReloadingBoostStateCtrl__changeEventDispatcher", 
    "_AutoReloadingBoostStateCtrl__getCurrentBoostTimelineState", 
    "_AutoReloadingBoostStateCtrl__getNewState", 
    "_AutoReloadingBoostStateCtrl__gunSettings", 
    "_AutoReloadingBoostStateCtrl__nextStateCallbackID", 
    "_AutoReloadingBoostStateCtrl__onTimeForStateHasCome", 
    "_AutoReloadingBoostStateCtrl__prevSnapshot", 
    "_AutoReloadingBoostStateCtrl__resetWaitingToStart", 
    "_AutoReloadingBoostStateCtrl__scheduleNextState", 
    "_AutoReloadingBoostStateCtrl__serverClipTime", 
    "_AutoReloadingBoostStateCtrl__snapshot", 
    "_AutoReloadingBoostStateCtrl__state", 
    "_AutoReloadingBoostStateCtrl__stateDuration", 
    "_AutoReloadingBoostStateCtrl__stateTotalTime", 
    "_AutoReloadingBoostStateCtrl__updateState", 
    "_SHOOT_MIN_TIME_TRASHOLD", 
    "clear", 
    "destroy", 
    "setReloadingTimeSnapshot"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl._AutoReloadingBoostStateCtrl__cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Client-Server Communication, Events and Handlers

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl._AutoReloadingBoostStateCtrl__getCurrentBoostTimelineState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl._AutoReloadingBoostStateCtrl__getNewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isBoostApplicable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl._AutoReloadingBoostStateCtrl__onTimeForStateHasCome

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl._AutoReloadingBoostStateCtrl__resetWaitingToStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl._AutoReloadingBoostStateCtrl__scheduleNextState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Timers and Scheduling

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl._AutoReloadingBoostStateCtrl__updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, stateDuration, stateTotalTime, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Damage and Destruction, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl.setReloadingTimeSnapshot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_AutoShootsCtrl__callbackID", 
    "_AutoShootsCtrl__clearCallback", 
    "_AutoShootsCtrl__isStarted", 
    "_AutoShootsCtrl__proxy", 
    "_AutoShootsCtrl__setCallback", 
    "_AutoShootsCtrl__update", 
    "destroy", 
    "process", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl._AutoShootsCtrl__clearCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Client-Server Communication, Events and Handlers

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl._AutoShootsCtrl__setCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reloadTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Client-Server Communication, Events and Handlers

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl._AutoShootsCtrl__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Damage and Destruction, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl.process

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft, prevTimeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Platform and System Integration

### gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_BurstSettings(size, interval, syncReloading)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "interval", 
    "size", 
    "syncReloading"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Client-Server Communication, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Resources and Configuration

### gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _BurstSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Resources and Configuration

### gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _BurstSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Resources and Configuration

### gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings.interval

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Resources and Configuration

### gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings.size

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Resources and Configuration

### gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings.syncReloading

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Client-Server Communication, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ClipSettings(size, interval)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "interval", 
    "size"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Resources and Configuration

### gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Resources and Configuration

### gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ClipSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Resources and Configuration

### gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ClipSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Resources and Configuration

### gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings.interval

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Resources and Configuration

### gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings.size

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Resources and Configuration

### gui.battle_control.controllers.consumables.ammo_ctrl._DEFAULT_GUN_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    {
      "name": "reloadEffect", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "autoReload", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "mechanicsParams", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "clip", 
      "type": "gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings"
    }, 
    {
      "name": "vehicleID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tags", 
      "type": "__builtin__.frozenset"
    }, 
    {
      "name": "extraReloadTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "shellChangeFactor", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "burst", 
      "type": "gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings"
    }, 
    {
      "name": "_GunSettings__crewBoundTotalFactor", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "shots", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "twinGunFactor", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "autoShoot", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Resources and Configuration

### gui.battle_control.controllers.consumables.ammo_ctrl._DUPLET_SHELLS_AMOUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_DualGunShellChangeTime(left, right, activeIdx)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "activeIdx", 
    "left", 
    "right"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _DualGunShellChangeTime object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _DualGunShellChangeTime object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime.activeIdx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime.left

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime.right

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "fromVehicle", 
    "getClipInterval", 
    "getCrewBoundTotalFactor", 
    "getLastAmmoCount", 
    "getPiercingPower", 
    "getShellChangeFactor", 
    "getShellDescriptor", 
    "getShotIndex", 
    "getShotSpeed", 
    "getTwinGunFactor", 
    "hasAutoBoost", 
    "hasAutoReload", 
    "hasAutoShoot", 
    "hasExtraShot", 
    "hasShellChangeFactor", 
    "isBurstAndClip", 
    "isCassetteClip", 
    "isControllableReload", 
    "isDualGun", 
    "isMagazineClip", 
    "isOnlyBurst", 
    "isRegularClip", 
    "isShellCalibration", 
    "isTwinGun", 
    "isUnlimitedClip", 
    "lowCurrentAmmo", 
    "temperatureParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Resources and Configuration

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.fromVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicleID, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Resources and Configuration

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getClipInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Resources and Configuration

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getCrewBoundTotalFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Crew and Skills, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getLastAmmoCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellsAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Resources and Configuration

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getPiercingPower

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Penetration and Ricochets

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getShellChangeFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getShellDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration, Ballistics and Shells, Battle Logic

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getShotIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Resources and Configuration

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getShotSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Resources and Configuration

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getTwinGunFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currShellsAmount, nextShellsAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Resources and Configuration

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.hasAutoBoost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Resources and Configuration

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.hasAutoReload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Resources and Configuration

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.hasAutoShoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Resources and Configuration

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.hasExtraShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Resources and Configuration

### gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.hasShellChangeFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._HUNDRED_PERCENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._IGNORED_RELOADING_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.15

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._TIME_CORRECTION_THRESHOLD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.01

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.consumables.ammo_ctrl.aggregateKpi

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.cached_property

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.ceil

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

ceil(x)

Return the ceiling of x as a float.
This is the smallest integral value >= x.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Client-Server Communication, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.ammo_ctrl.defaultdict"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.fabs

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

fabs(x)

Return the absolute value of the float x.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.getExtraReloadTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Localization and Text

### gui.battle_control.controllers.consumables.ammo_ctrl.getMechanicFromMechanicsParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mechanicParams, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.isMechanicInMechanicsParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mechanicParams, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.kpiFromCrewSkills

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Vehicle Customization, User Interface

### gui.battle_control.controllers.consumables.ammo_ctrl.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic

### gui.battle_control.controllers.consumables.ammo_ctrl.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic

## Relationships

- gui.battle_control.controllers.consumables.ammo_ctrl - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl._AutoReloadingBoostStateCtrl__onTimeForStateHasCome (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl._AutoReloadingBoostStateCtrl__scheduleNextState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl._AutoReloadingBoostStateCtrl__resetWaitingToStart (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl.setReloadingTimeSnapshot (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl._AutoReloadingBoostStateCtrl__getCurrentBoostTimelineState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl._AutoReloadingBoostStateCtrl__cancelCallback (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl._AutoReloadingBoostStateCtrl__getNewState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl.destroy (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl._AutoReloadingBoostStateCtrl__updateState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._AutoReloadingBoostStateCtrl.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReprInjector - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ReprInjector.simple (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReprInjector - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ReprInjector.withParent (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.canShootValidation (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.canChangeVehicleSetting (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.getAmmoMode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.getShellReloadTimes (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.temperatureGunAmmoState (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.getSpecialReloadMessage (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.getShootPossibility (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.stationaryReloadAmmoState (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.getShotsAmount (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.extraShotReloadState (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.ammoStates (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.chargeableBurstAmmoState (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesROCollection.isReloadingBlocked (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState - **INHERITS** -> gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState - **INHERITS** -> gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState.getSnapshot (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState.setTimes (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState.stopPredicateReloading (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState.startPredictedReloading (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeState.setReloadingBlock (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection - **INHERITS** -> gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection.getReadOnlyCopy (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection.ammoStates (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoStatesRWCollection.setAmmoStates (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.AutoReloadingBoostStates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl.reset (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl.process (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl._AutoShootsCtrl__setCallback (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl._AutoShootsCtrl__update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl.destroy (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._AutoShootsCtrl._AutoShootsCtrl__clearCallback (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot - **INHERITS** -> gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.isReloadingBlocked (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.getTimeLeft (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.getTimePassed (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.getBaseValue (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.getActualValue (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.isReloading (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot.isReloadingFinished (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ReloadingTimeSnapshot._ReloadingTimeSnapshot__getTimePassedFrom (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.consumables.ammo_ctrl - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.ammo_ctrl.ExtraShotClipStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.delayable (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.delay (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.isSkipable (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.skip (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.skipListenerNotification (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.processDelayer (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.MethodsRules.isDelayerProcessed (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayPlayer - **INHERITS** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayPlayer.changeSetting (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayPlayer._AmmoReplayPlayer__onAmmoSettingChanged (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayPlayer.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState - **INHERITS** -> gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState.getSnapshot (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState.stopPredicateReloading (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingState.startPredictedReloading (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.defaultdict - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.defaultdict.copy (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings.syncReloading (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings._make (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings.interval (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings._replace (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings._asdict (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl._BurstSettings.size (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.cached_property - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS.init (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS.checkAny (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS.get (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS.check (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.BONUS_CAPS.checkAll (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getCrewBoundTotalFactor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getShotIndex (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getShotSpeed (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.hasAutoBoost (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getClipInterval (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.hasExtraShot (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.hasAutoShoot (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getTwinGunFactor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.hasShellChangeFactor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.hasAutoReload (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getShellDescriptor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getPiercingPower (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getLastAmmoCount (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.fromVehicle (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings.getShellChangeFactor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoShootPossibility - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoShootPossibility - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoShootPossibility._member_type_ (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener.setNextShellCD (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener.setCurrentShellCD (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener.handleAmmoKey (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener.isActive (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState.fromComponentStatus (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState.stationaryBaseTime (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState.stationaryTimeLeft (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState.stationaryReloadState (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState.getShootPossibility (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.StationaryReloadAmmoState.isReloadingBlocked (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.SHELL_SET_RESULT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings._make (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings.interval (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings._replace (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings._asdict (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl._ClipSettings.size (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.KPI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.KPI - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl.KPI.name (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.KPI - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl.KPI.vehicleTypes (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.KPI - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl.KPI.type (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.KPI - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.KPI - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl.KPI.value (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.KPI - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl.KPI.specValue (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.KPI - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl.KPI.isDebuff (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.KPI - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl.KPI.isPositive (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.KPI - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl.KPI.situational (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.KPI - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.KPI.getDescriptionR (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.KPI - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.KPI.Type (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.KPI - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.KPI.Name (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.STATIONARY_RELOAD_STATE - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.STATIONARY_RELOAD_STATE.toString (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot.isReloading (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot.isReloadingFinished (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot.getBaseValue (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.IGunReloadingSnapshot.getActualValue (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **INHERITS** -> gui.shared.utils.MethodsRules.MethodsRules (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **INHERITS** -> gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setGunSettings (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__getPredictedLoadShells (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getIntuitionReloadInProcess (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getOrderedShellsLayout (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getGunReloadingState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.canShoot (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getNextSettingCode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.isGunReloading (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getCurrentShells (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setQuickChangerFactor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.preprocessStationaryGunReloadTime (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getGunSettings (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setNextShellCD (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.changeSetting (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.isShootPossible (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__notifyAboutAutoReloadTimeChanges (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getDualGunShellChangeTime (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.clearAmmo (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getSpecialReloadMessage (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.shellInAmmo (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setClipReloadTime (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.updateShellChangeTime (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getShellChangeTime (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.ammoStatesInfo (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__getPredictedNextShells (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.reloadClip (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getPredictedState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.updateAmmoStates (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.canQuickShellChange (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__computePredictedReloadingTime (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getShellsLayout (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__onCurrentShellChanged (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setDualGunShellChangeTime (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__updateAmmoStates (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__isClipResetAvailable (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__updatePartiallyReloadingState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getAllShellsQuantityLeft (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getShellsQuantityLeft (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.hasPreselectedShell (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__isInfiniteShell (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setShells (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setServerGunReloadTime (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.updateForNewSetup (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__isBattlePeriod (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.postBattle (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.resetShellsSettings (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getRelloadEffect (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setCurrentShellCD (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getClipPercentLeft (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.preprocessGunReloadTime (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getNextShellCD (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__getPredictedPartiallyReloadingTime (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__collectAmmoStates (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getStationaryReloadState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__getFirstAvailableShell (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setGunReloadTime (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getShellsOrderIter (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.setDualGunQuickChangeReady (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getQuickShellChangeTimes (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getShells (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getCurrentShellCD (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__shotFail (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.refreshGunReloading (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.handleAmmoChoice (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.getPartiallyReloadingClipState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__onNextShellChanged (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__canChangeShell (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.triggerReloadEffect (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController._AmmoController__updateStationaryReloadingState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayRecorder - **INHERITS** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoController (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayRecorder - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayRecorder.changeSetting (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayRecorder - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayRecorder.setGunReloadTime (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayRecorder - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.AmmoReplayRecorder.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ViewComponentsController - **INHERITS** -> gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.ViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ViewComponentsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ViewComponentsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl - **IMPORTS** -> math_utils (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.ammo_ctrl - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.ammo_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.ammo_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_control.controllers.consumables.ammo_ctrl._GunSettings (Instance found in module global namespace)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setSettings (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setModifiers (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setShells (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setCrew (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setAmmunitionSetups (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder._VehicleBuilder__setInvData (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setPostProgressionState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setRoleSlot (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder._VehicleBuilder__getUnpackedPostProgressionActionCDs (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.getResult (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder._VehicleBuilder__updateInvData (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder._VehicleBuilder__assertNotSet (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder.setStrCD (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.VehicleBuilder._VehicleBuilder__setExtData (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime.activeIdx (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime._make (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime._replace (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime.right (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime._asdict (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.ammo_ctrl._DualGunShellChangeTime.left (Runtime property descriptor)
- gui.battle_control.controllers.consumables.ammo_ctrl.AUTOLOADERBOOSTVIEWSTATES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.getGunReloadType (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.getRelloadEffect (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.reloadEnd (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy._ReloadEffectStrategy__reloadStartEffect (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.stop (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.onClipLoad (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.start (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.shotFail (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.updateReloadTime (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ReloadEffectStrategy.onAmmoStatesInfoUpdate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadRestriction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl.ReloadRestriction - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.ammo_ctrl.ReloadRestriction.getBy (Runtime class dictionary)
- gui.battle_control.controllers.consumables.ammo_ctrl.CANT_SHOOT_ERROR - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.ammo_ctrl - **IMPORTS** -> Event (Runtime module namespace reference)