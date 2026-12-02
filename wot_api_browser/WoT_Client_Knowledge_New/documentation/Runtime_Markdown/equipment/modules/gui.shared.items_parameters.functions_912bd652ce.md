# gui.shared.items_parameters.functions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.items_parameters.functions
- **Objects:** 114
- **Updated:** 2026-12-02 11:17:03

## Objects

### gui.shared.items_parameters.functions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/items_parameters/functions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "AggregatedCollectorHelper", 
    "BigWorld", 
    "ILobbyContext", 
    "KPI", 
    "LowChargeShotParams", 
    "MODULES", 
    "ShellCalibrationParams", 
    "VehicleMechanicKeys", 
    "_KpiDict", 
    "_getShellCalibrationParams", 
    "absolute_import", 
    "aggregateKpi", 
    "calculateAdditionalCrewLevelIncrease", 
    "convertModifiersList", 
    "createFakeTankmanDescr", 
    "crewMemberRealSkillLevel", 
    "defaultdict", 
    "dependency", 
    "division", 
    "extractCrewDescrs", 
    "extractModifier", 
    "formatCompatibles", 
    "getBasicShell", 
    "getBustleFeedDamage", 
    "getBustleFeedModifiedShells", 
    "getClientCoolingDelay", 
    "getClientShotDispersion", 
    "getHeatedShotDispersion", 
    "getInstalledModuleVehicle", 
    "getKpiFactors", 
    "getLowChargeReloadTime", 
    "getLowChargeShotDispersion", 
    "getMaxSteeringLockAngle", 
    "getPiercingCoefficientFromModifiers", 
    "getRocketAccelerationEnginePower", 
    "getRocketAccelerationKpiFactors", 
    "getShellCalibrationDamage", 
    "getShellCalibrationPiercingPower", 
    "getShellCalibrationShells", 
    "getShellParamsSwitcherModifiedShells", 
    "getTurboshaftEnginePower", 
    "getTypeOfCompactDescr", 
    "getVehicleDescrMechanicParams", 
    "getVehicleFactors", 
    "isStunParamVisible", 
    "isTemperatureGun", 
    "itemgetter", 
    "iteritems", 
    "itervalues", 
    "kpiFromCrewSkills", 
    "map", 
    "old_div", 
    "tankmen", 
    "text_styles", 
    "typing", 
    "utils", 
    "vehicleAttributeFactors", 
    "viewkeys"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.AggregatedCollectorHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_APPLIERS", 
    "_EMPTY_CHECKER", 
    "_MERGERS", 
    "collect", 
    "isEmpty"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.AggregatedCollectorHelper.collect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.AggregatedCollectorHelper"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.AggregatedCollectorHelper.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (opType, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.AggregatedCollectorHelper"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.shared.items_parameters.functions.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.shared.items_parameters.functions.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.shared.items_parameters.functions.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.functions.KPI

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

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.KPI.Name

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.KPI.Type

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.KPI.getDescriptionR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.KPI.getLongDescriptionR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.KPI.isDebuff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.functions.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.KPI.isPositive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.functions.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.KPI.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.functions.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.KPI.situational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.functions.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.KPI.specValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.functions.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.KPI.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.functions.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.KPI.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.functions.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.KPI.vehicleTypes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.functions.KPI"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.functions.LowChargeShotParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "almostFinishedTime", 
    "getDefaultMechanicsMiscAttributes", 
    "reloadTimeCoefficient"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.LowChargeShotParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.LowChargeShotParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.LowChargeShotParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.LowChargeShotParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.LowChargeShotParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.LowChargeShotParams"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.shared.items_parameters.functions.ShellCalibrationParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "applyDynModifiersToMechanics", 
    "forbiddenShells", 
    "getDefaultMechanicsMiscAttributes", 
    "isActiveMechanics", 
    "nonPenBonuses", 
    "penBonuses"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.functions.ShellCalibrationParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ShellCalibrationParams"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.functions.ShellCalibrationParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ShellCalibrationParams"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.functions.ShellCalibrationParams.applyDynModifiersToMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dynModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ShellCalibrationParams"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.functions.ShellCalibrationParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ShellCalibrationParams"
}

**Additional Topics:** Ballistics and Shells, User Interface, XML and Game Configuration

### gui.shared.items_parameters.functions.ShellCalibrationParams.isActiveMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.ShellCalibrationParams"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.functions.VehicleMechanicKeys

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.functions._KpiDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "addKPI", 
    "getCoeff", 
    "getFactor", 
    "getFactorTypes", 
    "getFactors", 
    "getKpi", 
    "getKpiIterator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions._KpiDict.addKPI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions._KpiDict"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions._KpiDict.getCoeff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, kpiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions._KpiDict"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions._KpiDict.getFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, kpiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions._KpiDict"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions._KpiDict.getFactorTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions._KpiDict"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions._KpiDict.getFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions._KpiDict"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions._KpiDict.getKpi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, kpiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions._KpiDict"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions._KpiDict.getKpiIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions._KpiDict"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions._getShellCalibrationParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gunDescr, shellDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.functions.aggregateKpi

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.calculateAdditionalCrewLevelIncrease

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, situationalBonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.items_parameters.functions.convertModifiersList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (modifiersList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.createFakeTankmanDescr

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.functions.crewMemberRealSkillLevel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.items_parameters.functions.defaultdict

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

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.items_parameters.functions.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.defaultdict"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.extractCrewDescrs

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.items_parameters.functions.extractModifier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (modifiers, name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.formatCompatibles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, collection)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.getBasicShell

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.functions.getBustleFeedDamage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr, shellDescr, baseDamage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.items_parameters.functions.getBustleFeedModifiedShells

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.functions.getClientCoolingDelay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, factors)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Timers and Scheduling

### gui.shared.items_parameters.functions.getClientShotDispersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, shotDispersionFactor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, User Interface

### gui.shared.items_parameters.functions.getHeatedShotDispersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (shotDispersion, descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.shared.items_parameters.functions.getInstalledModuleVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, itemDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.functions.getKpiFactors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.getLowChargeReloadTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr, baseReloadSpeed)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.getLowChargeShotDispersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr, originalShotDisp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.shared.items_parameters.functions.getMaxSteeringLockAngle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (axleSteeringLockAngles)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.getPiercingCoefficientFromModifiers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (modifiers)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Penetration and Ricochets

### gui.shared.items_parameters.functions.getRocketAccelerationEnginePower

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement, User Interface

### gui.shared.items_parameters.functions.getRocketAccelerationKpiFactors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.functions.getShellCalibrationDamage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr, shellDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, Damage and Destruction, User Interface

### gui.shared.items_parameters.functions.getShellCalibrationPiercingPower

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr, shellDescr, basePiercingPower)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, User Interface, Penetration and Ricochets

### gui.shared.items_parameters.functions.getShellCalibrationShells

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.functions.getShellParamsSwitcherModifiedShells

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.functions.getTurboshaftEnginePower

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.functions.getTypeOfCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.getVehicleDescrMechanicParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.items_parameters.functions.getVehicleFactors

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.functions.isStunParamVisible

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (shellDict)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.isTemperatureGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.itemgetter

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

itemgetter(item, ...) --> itemgetter object

Return a callable object that fetches the given item(s) from its operand.
After f = itemgetter(2), the call f(r) returns r[2].
After g = itemgetter(2, 5, 3), the call g(r) returns (r[2], r[5], r[3])

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Python API and Object Model

### gui.shared.items_parameters.functions.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.kpiFromCrewSkills

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.items_parameters.functions.map

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

imap(func, *iterables) --> imap object

Make an iterator that computes the function using arguments from
each of the iterables.  Like map() except that it returns
an iterator instead of a list and that it stops when the shortest
iterable is exhausted instead of filling in None for shorter
iterables.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Maps and Environment

### gui.shared.items_parameters.functions.map.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.functions.map"
}

**Additional Topics:** User Interface, Maps and Environment

### gui.shared.items_parameters.functions.old_div

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.functions.vehicleAttributeFactors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.shared.items_parameters.functions.viewkeys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.items_parameters.functions.map - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.functions.map - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.map.next (Runtime class dictionary)
- gui.shared.items_parameters.functions.KPI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.functions.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.functions.KPI.name (Runtime property descriptor)
- gui.shared.items_parameters.functions.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.functions.KPI.vehicleTypes (Runtime property descriptor)
- gui.shared.items_parameters.functions.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.functions.KPI.type (Runtime property descriptor)
- gui.shared.items_parameters.functions.KPI - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.shared.items_parameters.functions.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.functions.KPI.value (Runtime property descriptor)
- gui.shared.items_parameters.functions.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.functions.KPI.specValue (Runtime property descriptor)
- gui.shared.items_parameters.functions.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.functions.KPI.isDebuff (Runtime property descriptor)
- gui.shared.items_parameters.functions.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.functions.KPI.isPositive (Runtime property descriptor)
- gui.shared.items_parameters.functions.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.functions.KPI.situational (Runtime property descriptor)
- gui.shared.items_parameters.functions.KPI - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.KPI.getDescriptionR (Runtime class dictionary)
- gui.shared.items_parameters.functions.KPI - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.KPI.Type (Runtime class dictionary)
- gui.shared.items_parameters.functions.KPI - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.KPI.Name (Runtime class dictionary)
- gui.shared.items_parameters.functions.AggregatedCollectorHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.functions.AggregatedCollectorHelper - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.AggregatedCollectorHelper.collect (Runtime class dictionary)
- gui.shared.items_parameters.functions.AggregatedCollectorHelper - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.AggregatedCollectorHelper.isEmpty (Runtime class dictionary)
- gui.shared.items_parameters.functions.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.functions.LowChargeShotParams - **INHERITS** -> items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- gui.shared.items_parameters.functions.LowChargeShotParams - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.LowChargeShotParams._readMechanicsParams (Runtime class dictionary)
- gui.shared.items_parameters.functions.LowChargeShotParams - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.LowChargeShotParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- gui.shared.items_parameters.functions.LowChargeShotParams - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.LowChargeShotParams._applyMechanicsAttrs (Runtime class dictionary)
- gui.shared.items_parameters.functions - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- gui.shared.items_parameters.functions - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.shared.items_parameters.functions - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.items_parameters.functions - **IMPORTS** -> items.utils (Runtime module namespace reference)
- gui.shared.items_parameters.functions - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.shared.items_parameters.functions.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.items_parameters.functions.defaultdict - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.defaultdict.copy (Runtime class dictionary)
- gui.shared.items_parameters.functions._KpiDict - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.functions._KpiDict - **DECLARES_METHOD** -> gui.shared.items_parameters.functions._KpiDict.getKpi (Runtime class dictionary)
- gui.shared.items_parameters.functions._KpiDict - **DECLARES_METHOD** -> gui.shared.items_parameters.functions._KpiDict.getCoeff (Runtime class dictionary)
- gui.shared.items_parameters.functions._KpiDict - **DECLARES_METHOD** -> gui.shared.items_parameters.functions._KpiDict.getKpiIterator (Runtime class dictionary)
- gui.shared.items_parameters.functions._KpiDict - **DECLARES_METHOD** -> gui.shared.items_parameters.functions._KpiDict.addKPI (Runtime class dictionary)
- gui.shared.items_parameters.functions._KpiDict - **DECLARES_METHOD** -> gui.shared.items_parameters.functions._KpiDict.getFactors (Runtime class dictionary)
- gui.shared.items_parameters.functions._KpiDict - **DECLARES_METHOD** -> gui.shared.items_parameters.functions._KpiDict.getFactorTypes (Runtime class dictionary)
- gui.shared.items_parameters.functions._KpiDict - **DECLARES_METHOD** -> gui.shared.items_parameters.functions._KpiDict.getFactor (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.items_parameters.functions.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.update (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.items_parameters.functions.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.items_parameters.functions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.items_parameters.functions.ShellCalibrationParams - **INHERITS** -> items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- gui.shared.items_parameters.functions.ShellCalibrationParams - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ShellCalibrationParams.isActiveMechanics (Runtime class dictionary)
- gui.shared.items_parameters.functions.ShellCalibrationParams - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ShellCalibrationParams._applyMechanicsAttrs (Runtime class dictionary)
- gui.shared.items_parameters.functions.ShellCalibrationParams - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ShellCalibrationParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- gui.shared.items_parameters.functions.ShellCalibrationParams - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ShellCalibrationParams._readMechanicsParams (Runtime class dictionary)
- gui.shared.items_parameters.functions.ShellCalibrationParams - **DECLARES_METHOD** -> gui.shared.items_parameters.functions.ShellCalibrationParams.applyDynModifiersToMechanics (Runtime class dictionary)
- gui.shared.items_parameters.functions - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.items_parameters.functions.itemgetter - **INHERITS** -> __builtin__.object (Runtime class __bases__)