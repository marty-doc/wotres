# gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view
- **Objects:** 163
- **Updated:** 2026-12-02 11:11:37

## Objects

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/tooltips/vehicle_params_tooltip_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "ACTION_TYPES", 
    "AIMING_TIME_PROP_NAME", 
    "AUTORELOAD_TIME", 
    "AUTO_RELOAD_PROP_NAME", 
    "AUTO_SHOOT_CLIP_FIRE_RATE", 
    "BaseVehicleAdvancedParamsTooltipView", 
    "BaseVehicleParamsTooltipView", 
    "BonusCreationParams", 
    "CHASSIS_REPAIR_TIME", 
    "DUAL_ACCURACY_COOLING_DELAY", 
    "DUAL_GUN_CHARGE_TIME", 
    "KPI", 
    "NoteThemeEnum", 
    "PIERCING_DISTANCES", 
    "R", 
    "RELOAD_TIME_PROP_NAME", 
    "RELOAD_TIME_SECS_PROP_NAME", 
    "ROCKET_ACCELERATION_ENGINE_POWER", 
    "SHOT_DISPERSION_ANGLE", 
    "TURBOSHAFT_ENGINE_POWER", 
    "TURBOSHAFT_INVISIBILITY_MOVING_FACTOR", 
    "TURBOSHAFT_INVISIBILITY_STILL_FACTOR", 
    "TYPE_CHECKING", 
    "ValueStyleEnum", 
    "VehicleAdvancedParamsTooltipView", 
    "VehicleAvgParamsTooltipView", 
    "VehicleParamsCategory", 
    "VehicleParamsItem", 
    "VehicleParamsNote", 
    "VehicleParamsTooltipViewModel", 
    "ViewImpl", 
    "ViewSettings", 
    "_BONUS_TYPES_ORDER", 
    "_CREW_ICON", 
    "_CREW_TYPES", 
    "_MULTI_KPI_PARAMS", 
    "_PARAMS_WITH_AGGREGATED_PENALTIES", 
    "_TYPE_ITEMS_COMPARATORS", 
    "_bonusCmp", 
    "_getBonusID", 
    "_getBonusName", 
    "_isDowngradedInstanceOfInstalled", 
    "_isUpgradedInstanceOfInstalled", 
    "_optDeviceCmp", 
    "backport", 
    "collections", 
    "combineParameterInfos", 
    "constants", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "getVehicleParameterText", 
    "i18n", 
    "isAppropriateVehicle", 
    "isRelativeParameter", 
    "isRomanNumberForbidden", 
    "isSituationalBonus", 
    "isTemperatureGun", 
    "param_formatter", 
    "parseIntCompactDescr", 
    "partial", 
    "perks", 
    "tankmen", 
    "vehicles"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ACTION_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BIT_PACK", 
    "FEATURE", 
    "MODIFICATION", 
    "PAIR_MODIFICATION"
  ], 
  "bases": []
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.AIMING_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

aimingTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.AUTORELOAD_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

autoReloadTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.AUTO_RELOAD_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

autoReloadTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.AUTO_SHOOT_CLIP_FIRE_RATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

autoShootClipFireRate

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_BaseVehicleAdvancedParamsTooltipView__getTitleStr", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_getAutoReloadTimeDescription", 
    "_getAutoReloadTimeExtendedDescription", 
    "_getShotDispersionAngleDescription", 
    "_hasExtendedInfo"
  ], 
  "bases": [
    "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView._BaseVehicleAdvancedParamsTooltipView__getTitleStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, titleParamName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView._getAutoReloadTimeDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView._getAutoReloadTimeExtendedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView._getShotDispersionAngleDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView"
}

**Additional Topics:** Aiming and Accuracy, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView._hasExtendedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_context", 
    "_extendedData", 
    "_fillModel", 
    "_formatValueText", 
    "_hasPerksBonuses", 
    "_onLoading", 
    "_paramName", 
    "_supportAdvanced", 
    "vehicle", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView._formatValueText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (style, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

BonusCreationParams(bnsType, bnsId, pInfo, scheme, isSituational, vehPostProgressionBonusLevels)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bnsId", 
    "bnsType", 
    "isSituational", 
    "pInfo", 
    "scheme", 
    "vehPostProgressionBonusLevels"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BonusCreationParams object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BonusCreationParams object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams.bnsId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams.bnsType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams.isSituational

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams.pInfo

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams.scheme

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams.vehPostProgressionBonusLevels

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.CHASSIS_REPAIR_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

chassisRepairTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.DUAL_ACCURACY_COOLING_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dualAccuracyCoolingDelay

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, Crew and Skills, Equipment and Consumables, Timers and Scheduling

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.DUAL_GUN_CHARGE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

chargeTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.Name

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.Type

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.getDescriptionR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.getLongDescriptionR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.isDebuff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.isPositive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.situational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.specValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.vehicleTypes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.NoteThemeEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AUTORELOADTIME", 
    "CONTENT", 
    "TEXTONLY", 
    "WARNING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.NoteThemeEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.NoteThemeEnum"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.R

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

**Additional Topics:** XML and Game Configuration, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.RELOAD_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reloadTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.RELOAD_TIME_SECS_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reloadTimeSecs

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ROCKET_ACCELERATION_ENGINE_POWER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rocketAccelerationEnginePower

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.SHOT_DISPERSION_ANGLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shotDispersionAngle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.TURBOSHAFT_ENGINE_POWER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftEnginePower

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.TURBOSHAFT_INVISIBILITY_MOVING_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftInvisibilityMovingFactor

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Detection and Visibility, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.TURBOSHAFT_INVISIBILITY_STILL_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftInvisibilityStillFactor

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Detection and Visibility, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ValueStyleEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "GREENBRIGHT", 
    "RED", 
    "WHITEORANGE", 
    "WHITESPANISH", 
    "YELLOW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ValueStyleEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ValueStyleEnum"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_VehicleAdvancedParamsTooltipView__getBonusIcon", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillActiveVehicleParamItem", 
    "_fillBonuses", 
    "_fillFootNotes", 
    "_fillModel", 
    "_getAutoReloadTimeDescription", 
    "_getAutoReloadTimeExtendedDescription", 
    "_getTooltipGroupingForBonus", 
    "_hasExtendedInfo"
  ], 
  "bases": [
    "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._VehicleAdvancedParamsTooltipView__getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._fillActiveVehicleParamItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemModel, bonusCreationParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._fillBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._fillFootNotes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, hasSituational)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._getAutoReloadTimeDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._getAutoReloadTimeExtendedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._getTooltipGroupingForBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._hasExtendedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAvgParamsTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_AVG_TO_RANGE_PARAMETER_NAME", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel"
  ], 
  "bases": [
    "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAvgParamsTooltipView._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAvgParamsTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getItems", 
    "getItemsType", 
    "getTitle", 
    "setItems", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory.getItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory.setItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getAsteriskIcon", 
    "getIcon", 
    "getIsEnabled", 
    "getTitle", 
    "getValue", 
    "setAsteriskIcon", 
    "setIcon", 
    "setIsEnabled", 
    "setTitle", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.getAsteriskIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.getIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.setAsteriskIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.setIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "getTheme", 
    "getTitle", 
    "setIcon", 
    "setTheme", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote.getTheme

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote.setTheme

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_initialize", 
    "getCategories", 
    "getCategoriesType", 
    "getDescription", 
    "getFooterNotes", 
    "getFooterNotesType", 
    "getHeaderNotes", 
    "getHeaderNotesType", 
    "getIcon", 
    "getIsAdvanced", 
    "getIsNotFullCrew", 
    "getPenalties", 
    "getPenaltiesType", 
    "getTitle", 
    "getUnitOfMeasurement", 
    "setCategories", 
    "setDescription", 
    "setFooterNotes", 
    "setHeaderNotes", 
    "setIcon", 
    "setIsAdvanced", 
    "setIsNotFullCrew", 
    "setPenalties", 
    "setTitle", 
    "setUnitOfMeasurement"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getCategories

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getCategoriesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getFooterNotes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getFooterNotesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getHeaderNotes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getHeaderNotesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getIsAdvanced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getIsNotFullCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getPenalties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getPenaltiesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getUnitOfMeasurement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setCategories

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setFooterNotes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setHeaderNotes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setIsAdvanced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setIsNotFullCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setPenalties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setUnitOfMeasurement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view._CREW_ICON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

all

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view._bonusCmp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x, y)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view._getBonusID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bnsType, bnsId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view._getBonusName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view._isDowngradedInstanceOfInstalled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (installedDevices, deviceDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view._isUpgradedInstanceOfInstalled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (installedDevices, deviceDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view._optDeviceCmp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x, y)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.combineParameterInfos

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (paramInfos)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.g_currentPreviewVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.getVehicleParameterText

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.isAppropriateVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusName, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.isRelativeParameter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (paramName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.isRomanNumberForbidden

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.isSituationalBonus

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.isTemperatureGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.parseIntCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAvgParamsTooltipView - **INHERITS** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAvgParamsTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAvgParamsTooltipView._fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote.getIcon (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote.getTheme (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote.getTitle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote.setIcon (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote.setTitle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsNote.setTheme (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView - **INHERITS** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView._BaseVehicleAdvancedParamsTooltipView__getTitleStr (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView._getAutoReloadTimeDescription (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView._getShotDispersionAngleDescription (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView._getAutoReloadTimeExtendedDescription (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView._fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView._hasExtendedInfo (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.NoteThemeEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.NoteThemeEnum - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.NoteThemeEnum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setUnitOfMeasurement (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getIsAdvanced (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getCategoriesType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getCategories (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getFooterNotesType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getPenaltiesType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getUnitOfMeasurement (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getHeaderNotes (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setFooterNotes (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setHeaderNotes (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getPenalties (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setIsAdvanced (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getIsNotFullCrew (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setIsNotFullCrew (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setPenalties (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getHeaderNotesType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setCategories (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.getFooterNotes (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView._formatValueText (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView._fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView.vehicle (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view - **IMPORTS** -> gui.shared.items_parameters.formatters (Runtime module namespace reference)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams.bnsType (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams._make (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams._replace (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams._asdict (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams.isSituational (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams.vehPostProgressionBonusLevels (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams.pInfo (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams.bnsId (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BonusCreationParams.scheme (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view - **IMPORTS** -> collections (Runtime module namespace reference)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView - **INHERITS** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._fillActiveVehicleParamItem (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._getTooltipGroupingForBonus (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._VehicleAdvancedParamsTooltipView__getBonusIcon (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._getAutoReloadTimeDescription (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._fillFootNotes (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._fillBonuses (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._getAutoReloadTimeExtendedDescription (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleAdvancedParamsTooltipView._hasExtendedInfo (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.name (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.vehicleTypes (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.type (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.value (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.specValue (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.isDebuff (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.isPositive (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.situational (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.getDescriptionR (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.Type (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.KPI.Name (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ValueStyleEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ValueStyleEnum - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.ValueStyleEnum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view - **IMPORTS** -> items.perks (Runtime module namespace reference)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.setAsteriskIcon (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.setValue (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.getIcon (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.getAsteriskIcon (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.setTitle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.getIsEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.setIsEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.getTitle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.getValue (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem.setIcon (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsItem._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory.setItems (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory.getItems (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory.setTitle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory.getItemsType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory.getTitle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.VehicleParamsCategory._initialize (Runtime class dictionary)