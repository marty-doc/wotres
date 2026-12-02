# gui.shared.items_parameters.formatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.items_parameters.formatters
- **Objects:** 315
- **Updated:** 2026-12-02 11:17:02

## Objects

### gui.shared.items_parameters.formatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/items_parameters/formatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 160, 
  "attribute_names": [
    "AUTO_RELOAD_PROP_NAME", 
    "AUTO_SHOOT_CLIP_FIRE_RATE", 
    "AVG_DAMAGE_PER_SECOND", 
    "BASE_SCHEME", 
    "BURST_COUNT", 
    "BURST_FIRE_RATE", 
    "BURST_SIZE", 
    "BURST_TIME_INTERVAL", 
    "BonusTypes", 
    "CHASSIS_REPAIR_TIME", 
    "CHASSIS_REPAIR_TIME_YOH", 
    "COLORLESS_SCHEME", 
    "CONTINUOUS_DAMAGE_PER_SECOND", 
    "CONTINUOUS_SHOTS_PER_MINUTE", 
    "CRITICAL_HIT_CHANCE", 
    "CRITICAL_HIT_CHANCE_TYPE_DYN_PATH", 
    "ChangeCondition", 
    "CriticalHitChanceType", 
    "DAMAGE_INTERPOLATION_DIST_LAST", 
    "DELTA_PARAMS_SETTING", 
    "DISPERSION_RADIUS", 
    "DUAL_ACCURACY_COOLING_DELAY", 
    "DUAL_GUN_CHARGE_TIME", 
    "DUAL_GUN_RATE_TIME", 
    "EXTRACTED_BONUS_SCHEME", 
    "FORMAT_NAME_C_S_VALUE_S_UNITS", 
    "FORMAT_SETTINGS", 
    "HANGAR_ALIASES", 
    "ITEMS_PARAMS_LIST", 
    "ITEM_TYPES", 
    "KPI", 
    "KPI_FORMATTERS", 
    "LOG_ERROR", 
    "MAX_STEERING_LOCK_ANGLE", 
    "MEASURE_UNITS", 
    "MEASURE_UNITS_NO_BRACKETS", 
    "MENU", 
    "MULTIPLE_MEASURE_UNITS_PARAMS", 
    "MULTIPLE_TITLES_PARAMS", 
    "NORMALIZATION_ANGLE", 
    "NO_BONUS_BASE_SCHEME", 
    "NO_BONUS_SIMPLIFIED_SCHEME", 
    "PARAMS_GROUPS", 
    "PARAM_STATE", 
    "PENETRATION_LOSS", 
    "R", 
    "RELATIVE_PARAMS", 
    "RELOAD_TIME_PROP_NAME", 
    "RES_ICONS", 
    "RICOCHET_ANGLE", 
    "ROCKET_ACCELERATION_ENGINE_POWER", 
    "ROCKET_ACCELERATION_REUSE_AND_DURATION", 
    "ROCKET_ACCELERATION_SPEED_LIMITS", 
    "SHELL_LOADING_TIME_PROP_NAME", 
    "SHELL_RELOADING_TIME_PROP_NAME", 
    "SHOT_DISPERSION_ANGLE", 
    "SIMPLIFIED_SCHEME", 
    "SITUATIONAL_SCHEME", 
    "SMART_ROUND_PARAMS", 
    "TEMPERATURE_AVG_DAMAGE_PER_MINUTE", 
    "TEMPERATURE_RELOAD_TIME", 
    "TOOLTIPS_CONSTANTS", 
    "TURBOSHAFT_ENGINE_POWER", 
    "TURBOSHAFT_INVISIBILITY_MOVING_FACTOR", 
    "TURBOSHAFT_INVISIBILITY_STILL_FACTOR", 
    "TURBOSHAFT_SPEED_MODE_SPEED", 
    "TURBOSHAFT_SWITCH_TIME", 
    "TWIN_GUN_RELOAD_ONE_GUN_TIME", 
    "TWIN_GUN_RELOAD_TIME", 
    "TWIN_GUN_RELOAD_TWO_GUN_TIME", 
    "TWIN_GUN_SWITCH_FIRE_MODE_TIME", 
    "TWIN_GUN_TOP_SPEED", 
    "TYPE_CHECKING", 
    "VEHICLE_PARAMS", 
    "WHEELED_SPEED_MODE_SPEED", 
    "WHEELED_SWITCH_OFF_TIME", 
    "WHEELED_SWITCH_ON_TIME", 
    "WHEELED_SWITCH_TIME", 
    "_COLON", 
    "_COUNT_OF_AUTO_RELOAD_SLOTS_TIMES_TO_SHOW_IN_INFO", 
    "_DASH", 
    "_EQUAL_TO_ZERO_LITERAL", 
    "_NBSP", 
    "_SLASH", 
    "_STATES_INDEX_IN_COLOR_MAP", 
    "_applyFormat", 
    "_autoReloadPreprocessor", 
    "_cutDigits", 
    "_deltaWrapper", 
    "_getDeltaSettings", 
    "_getRoundReload", 
    "_integralFormat", 
    "_listFormat", 
    "_niceFormat", 
    "_niceListFormat", 
    "_niceListFormatWithoutNone", 
    "_niceRangeFormat", 
    "_percentFormat", 
    "_plusPercentFormat", 
    "absolute_import", 
    "artefacts", 
    "backport", 
    "chain", 
    "clipFireRatePreprocessor", 
    "colorize", 
    "colorizedFormatParameter", 
    "colorizedFullFormatParameter", 
    "decimal_round", 
    "formatCriticalHitChance", 
    "formatModuleParamName", 
    "formatNameColonValue", 
    "formatParamNameColonValueUnits", 
    "formatParameter", 
    "formatParameterDelta", 
    "formatVehicleParamName", 
    "getAllParametersTitles", 
    "getBonusIcon", 
    "getBonusIconRes", 
    "getCommonParam", 
    "getFormattedParamsList", 
    "getGroupPenaltyIcon", 
    "getMeasureParamName", 
    "getMeasureUnitsForParameter", 
    "getParameterBigIconPath", 
    "getParameterSmallIconPath", 
    "getPenaltyIcon", 
    "getPenaltyIconRes", 
    "getRelativeDiffParams", 
    "getTitleParamName", 
    "getTypeOfCompactDescr", 
    "hasGroupPenalties", 
    "i18n", 
    "isDiffEnoughToDisplay", 
    "isRelativeParameter", 
    "isRelativeParameterVisible", 
    "isValidEmptyValue", 
    "isValidKey", 
    "iteritems", 
    "kpiFormatNoSignValue", 
    "kpiFormatValue", 
    "lzip", 
    "makeString", 
    "measureUnitsForParameter", 
    "namedtuple", 
    "needUseYohChassisRepairTime", 
    "packSituationalIcon", 
    "param", 
    "round_py2_style", 
    "shotDispersionAnglePreprocessor", 
    "simplifiedDeltaParameter", 
    "text_styles", 
    "unicode", 
    "vehicles", 
    "zip"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.AUTO_RELOAD_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

autoReloadTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.AUTO_SHOOT_CLIP_FIRE_RATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

autoShootClipFireRate

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.AVG_DAMAGE_PER_SECOND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

avgDamagePerSecond

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.items_parameters.formatters.BURST_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

burstCount

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.BURST_FIRE_RATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

burstFireRate

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.BURST_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

burstSize

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.BURST_TIME_INTERVAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

burstTimeInterval

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.BonusTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BASE_MODIFICATION", 
    "BATTLE_BOOSTER", 
    "EQUIPMENT", 
    "EXTRA", 
    "OPTIONAL_DEVICE", 
    "PAIR_MODIFICATION", 
    "PERK", 
    "POSSIBLE", 
    "ROLE", 
    "SKILL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.CHASSIS_REPAIR_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

chassisRepairTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.formatters.CHASSIS_REPAIR_TIME_YOH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

chassisRepairTimeYoh

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.formatters.CONTINUOUS_DAMAGE_PER_SECOND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

continuousDamagePerSecond

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.items_parameters.formatters.CONTINUOUS_SHOTS_PER_MINUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

continuousShotsPerMinute

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.CRITICAL_HIT_CHANCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

criticalHitChance

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.items_parameters.formatters.ChangeCondition

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ChangeCondition(predicate, alternativeParameter)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "alternativeParameter", 
    "predicate"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.ChangeCondition._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.ChangeCondition"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.ChangeCondition._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ChangeCondition object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.ChangeCondition"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.ChangeCondition._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ChangeCondition object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.ChangeCondition"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.ChangeCondition.alternativeParameter

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.formatters.ChangeCondition"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.ChangeCondition.predicate

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.formatters.ChangeCondition"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.CriticalHitChanceType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "DECREASED", 
    "INCREASED", 
    "STANDARD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.items_parameters.formatters.CriticalHitChanceType._member_type_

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
  "owner_class": "gui.shared.items_parameters.formatters.CriticalHitChanceType"
}

**Additional Topics:** Damage and Destruction, User Interface, Localization and Text

### gui.shared.items_parameters.formatters.DAMAGE_INTERPOLATION_DIST_LAST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

500.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.items_parameters.formatters.DISPERSION_RADIUS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dispertionRadius

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.shared.items_parameters.formatters.DUAL_ACCURACY_COOLING_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dualAccuracyCoolingDelay

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, User Interface, Timers and Scheduling

### gui.shared.items_parameters.formatters.DUAL_GUN_CHARGE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

chargeTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.DUAL_GUN_RATE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rateTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.FORMAT_NAME_C_S_VALUE_S_UNITS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{paramName} {paramValue} {paramUnits}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.HANGAR_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 56, 
  "attribute_names": [
    "ALERT_MESSAGE_BLOCK", 
    "AMMUNITION_PANEL", 
    "AMMUNITION_PANEL_INJECT", 
    "AMMUNITION_SETUP_VIEW_INJECT", 
    "AMMUNITION_SETUP_VIEW_VEHICLE_PARAMS", 
    "BATTLEPASS_TANK_CAROUSEL", 
    "BATTLE_MATTERS_ENTRY_POINT", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CAROUSEL_EVENT_ENTRY_HOLDER", 
    "CHALLENGES_EVENT_BANNER", 
    "CREW_PANEL_INJECT", 
    "EPICBATTLE_TANK_CAROUSEL", 
    "EPIC_PRIME_TIME", 
    "EPIC_WIDGET", 
    "EVENT_BAN_INFO_COMPONENT", 
    "EVENT_COINS_COMPONENT", 
    "EVENT_CREW_BOOSTER_COMPONENT", 
    "EVENT_CREW_HEALING_COMPONENT", 
    "EVENT_QUESTS_COMPONENT", 
    "EVENT_TANK_RENT_COMPONENT", 
    "HE20_EVENT_ENTRY_POINT", 
    "HEADER", 
    "LIVE_OPS_WEB_EVENTS_ENTRY_POINT", 
    "MAPBOX_TANK_CAROUSEL", 
    "PERSONAL_RESERVES_WIDGET_INJECT", 
    "PLAYER_SATISFACTION_WIDGET", 
    "POST_PROGRESSION_CMP_INJECT", 
    "POST_PROGRESSION_INJECT", 
    "POST_PROGRESSION_VEHICLE_PARAMS", 
    "POST_PROGRESSION_VIEW", 
    "PRESTIGE_PROGRESS_WIDGET", 
    "PROGRESSIVE_REWARD_WIDGET", 
    "RANKED_PRIME_TIME", 
    "RANKED_TANK_CAROUSEL", 
    "RANKED_WIDGET", 
    "RESEARCH_PANEL", 
    "RESOURCE_WELL_EVENT_BANNER", 
    "SENIORITY_AWARDS_EVENT_BANNER", 
    "STRONGHOLD_EVENT_BANNER", 
    "TANK_CAROUSEL", 
    "TANK_CAROUSEL_UI", 
    "VEHICLE_PARAMETERS", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_MIXED", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NEGATIVE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NONE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_POSITIVE", 
    "VEH_PARAM_RENDERER_STATE_ADVANCED", 
    "VEH_PARAM_RENDERER_STATE_EXTRA", 
    "VEH_PARAM_RENDERER_STATE_LINE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_BOTTOM", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.items_parameters.formatters.ITEM_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.KPI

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

### gui.shared.items_parameters.formatters.KPI.Name

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.KPI.Type

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.KPI.getDescriptionR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.KPI.getLongDescriptionR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.KPI.isDebuff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.formatters.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.KPI.isPositive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.formatters.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.KPI.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.formatters.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.KPI.situational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.formatters.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.KPI.specValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.formatters.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.KPI.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.formatters.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.KPI.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.formatters.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.KPI.vehicleTypes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.formatters.KPI"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.formatters.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.MAX_STEERING_LOCK_ANGLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

maxSteeringLockAngle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.MENU

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2537, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER_BONUS_BOOSTER_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_FL_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_XP", 
    "BOOSTER_BONUS_ENUM", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_ENUM", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_REPAIR", 
    "BOOSTER_DESCRIPTION_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_EFFECTTIME", 
    "BOOSTER_DESCRIPTION_EFFECTVALUETIME", 
    "BOOSTER_DESCRIPTION_ENUM", 
    "BOOSTER_INFLUENCE_BOOSTER_CREDITS", 
    "BOOSTER_INFLUENCE_BOOSTER_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FL_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_XP", 
    "BOOSTER_INFLUENCE_ENUM", 
    "BOOSTER_LABEL_BOOSTER_CREDITS", 
    "BOOSTER_LABEL_BOOSTER_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_XP", 
    "BOOSTER_LIMIT_BOOSTER_FL_XP", 
    "BOOSTER_LIMIT_ENUM", 
    "BOOSTER_QUALITY_BIG", 
    "BOOSTER_QUALITY_ENUM", 
    "BOOSTER_QUALITY_MEDIUM", 
    "BOOSTER_QUALITY_SMALL", 
    "BOOSTER_USERNAME_BOOSTER_CREDITS", 
    "BOOSTER_USERNAME_BOOSTER_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_FL_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_REPAIR", 
    "BOOSTER_USERNAME_BOOSTER_XP", 
    "BOOSTER_USERNAME_ENUM", 
    "BROWSER_CUSTOMTITLE_ENUM", 
    "BROWSER_CUSTOMTITLE_FORT_CONGRATULATION", 
    "BROWSER_CUSTOMTITLE_FORT_OFFENSIVERESULT", 
    "BROWSER_DATAUNAVAILABLE_DESCRIPTION", 
    "BROWSER_DATAUNAVAILABLE_HEADER", 
    "BROWSER_WINDOW_TITLE", 
    "CAROUSELFILTER_IGR", 
    "CAROUSEL_TANK_FILTER_ALL", 
    "CAROUSEL_TANK_FILTER_ASSAULT", 
    "CAROUSEL_TANK_FILTER_AT_SPG", 
    "CAROUSEL_TANK_FILTER_BREAK", 
    "CAROUSEL_TANK_FILTER_CANINSTALLATTACHMENTS", 
    "CAROUSEL_TANK_FILTER_HEAVYTANK", 
    "CAROUSEL_TANK_FILTER_LIGHTTANK", 
    "CAROUSEL_TANK_FILTER_MEDIUMTANK", 
    "CAROUSEL_TANK_FILTER_OWN3DSTYLE", 
    "CAROUSEL_TANK_FILTER_READY", 
    "CAROUSEL_TANK_FILTER_SCOUT", 
    "CAROUSEL_TANK_FILTER_SNIPER", 
    "CAROUSEL_TANK_FILTER_SPG", 
    "CAROUSEL_TANK_FILTER_SUPPORT", 
    "CAROUSEL_TANK_FILTER_UNIVERSAL", 
    "CENTERISAVAILABLE", 
    "CENTERISUNAVAILABLE", 
    "CLASSES_ANYTYPE", 
    "CLASSES_AT_SPG", 
    "CLASSES_HEAVYTANK", 
    "CLASSES_LIGHTTANK", 
    "CLASSES_MEDIUMTANK", 
    "CLASSES_SHORT_ALLIANCE_FRANCE", 
    "CLASSES_SHORT_ALLIANCE_GERMANY", 
    "CLASSES_SHORT_ALLIANCE_USA", 
    "CLASSES_SHORT_ALLIANCE_USSR", 
    "CLASSES_SHORT_AT_SPG", 
    "CLASSES_SHORT_ENUM", 
    "CLASSES_SHORT_HEAVYTANK", 
    "CLASSES_SHORT_LIGHTTANK", 
    "CLASSES_SHORT_MEDIUMTANK", 
    "CLASSES_SHORT_SPG", 
    "CLASSES_SPG", 
    "COMMON_PREMIUMBUY", 
    "COMMON_PREMIUMCONTINUE", 
    "CONTEXTMENU_ACCEPTINVITATIONTOSQUAD", 
    "CONTEXTMENU_ADDTOFRIENDS", 
    "CONTEXTMENU_ADDTOIGNORED", 
    "CONTEXTMENU_APPEAL", 
    "CONTEXTMENU_ASSIGNOFFICER", 
    "CONTEXTMENU_ASSIGNPRIVATE", 
    "CONTEXTMENU_BOT", 
    "CONTEXTMENU_BOTNOACTIONS", 
    "CONTEXTMENU_BUY", 
    "CONTEXTMENU_BUYANDEQUIP", 
    "CONTEXTMENU_BUYORTRADEIN", 
    "CONTEXTMENU_CANCELBUY", 
    "CONTEXTMENU_CLANINFO", 
    "CONTEXTMENU_COMMENDBACK", 
    "CONTEXTMENU_COMMENDFIRST", 
    "CONTEXTMENU_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### gui.shared.items_parameters.formatters.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### gui.shared.items_parameters.formatters.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage

### gui.shared.items_parameters.formatters.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.formatters.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.formatters.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.items_parameters.formatters.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.items_parameters.formatters.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.formatters.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.shared.items_parameters.formatters.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.MENU"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.formatters.NORMALIZATION_ANGLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

normalizationAngle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Penetration and Ricochets

### gui.shared.items_parameters.formatters.PARAM_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BETTER", 
    "NORMAL", 
    "NOT_APPLICABLE", 
    "SITUATIONAL", 
    "WORSE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.PENETRATION_LOSS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

penetrationLoss

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Penetration and Ricochets

### gui.shared.items_parameters.formatters.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.shared.items_parameters.formatters.RELOAD_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reloadTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.items_parameters.formatters.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.items_parameters.formatters.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.items_parameters.formatters.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.items_parameters.formatters.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.items_parameters.formatters.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.items_parameters.formatters.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.items_parameters.formatters.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.items_parameters.formatters.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.items_parameters.formatters.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.formatters.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.items_parameters.formatters.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.items_parameters.formatters.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.items_parameters.formatters.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.items_parameters.formatters.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Vehicles

### gui.shared.items_parameters.formatters.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Vehicles

### gui.shared.items_parameters.formatters.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, File System and Packages, User Interface, Vehicles

### gui.shared.items_parameters.formatters.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, File System and Packages, User Interface, Vehicles

### gui.shared.items_parameters.formatters.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Vehicles

### gui.shared.items_parameters.formatters.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.items_parameters.formatters.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.items_parameters.formatters.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.items_parameters.formatters.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.formatters.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.shared.items_parameters.formatters.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.formatters.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.formatters.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.formatters.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface, File System and Packages, Vehicles

### gui.shared.items_parameters.formatters.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.items_parameters.formatters.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.items_parameters.formatters.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.formatters.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.formatters.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.formatters.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.items_parameters.formatters.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.formatters.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.formatters.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.formatters.RICOCHET_ANGLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ricochetAngle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Penetration and Ricochets

### gui.shared.items_parameters.formatters.ROCKET_ACCELERATION_ENGINE_POWER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rocketAccelerationEnginePower

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.formatters.ROCKET_ACCELERATION_REUSE_AND_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rocketAccelerationReuseAndDuration

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.formatters.ROCKET_ACCELERATION_SPEED_LIMITS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rocketAccelerationSpeedLimits

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicle Physics and Movement, User Interface

### gui.shared.items_parameters.formatters.SHELL_LOADING_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shellLoadingTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.formatters.SHELL_RELOADING_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shellReloadingTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.formatters.SHOT_DISPERSION_ANGLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shotDispersionAngle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.shared.items_parameters.formatters.TEMPERATURE_AVG_DAMAGE_PER_MINUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

temperatureAvgDamagePerMinute

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.items_parameters.formatters.TEMPERATURE_RELOAD_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

temperatureReloadTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.TURBOSHAFT_ENGINE_POWER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftEnginePower

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.TURBOSHAFT_INVISIBILITY_MOVING_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftInvisibilityMovingFactor

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Detection and Visibility, User Interface

### gui.shared.items_parameters.formatters.TURBOSHAFT_INVISIBILITY_STILL_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftInvisibilityStillFactor

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Detection and Visibility, User Interface

### gui.shared.items_parameters.formatters.TURBOSHAFT_SPEED_MODE_SPEED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftSpeedModeSpeed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.formatters.TURBOSHAFT_SWITCH_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftSwitchTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.TWIN_GUN_RELOAD_ONE_GUN_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reloadTimeSingleGun

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.TWIN_GUN_RELOAD_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

twinGunReloadTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.TWIN_GUN_RELOAD_TWO_GUN_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reloadTimeTwinGun

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.TWIN_GUN_SWITCH_FIRE_MODE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

twinGunSwitchFireModeTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.items_parameters.formatters.TWIN_GUN_TOP_SPEED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

twinGunTopSpeed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.formatters.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.WHEELED_SPEED_MODE_SPEED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wheeledSpeedModeSpeed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.formatters.WHEELED_SWITCH_OFF_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wheeledSwitchOffTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.WHEELED_SWITCH_ON_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wheeledSwitchOnTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.WHEELED_SWITCH_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wheeledSwitchTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters._COUNT_OF_AUTO_RELOAD_SLOTS_TIMES_TO_SHOW_IN_INFO

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters._EQUAL_TO_ZERO_LITERAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

~0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters._NBSP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

77041

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters._applyFormat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, state, settings, doSmartRound, colorScheme)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters._autoReloadPreprocessor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reloadTimes, rowStates)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.items_parameters.formatters._cutDigits

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters._deltaWrapper

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fn)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters._getDeltaSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.items_parameters.formatters._getRoundReload

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.chain"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.chain"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.clipFireRatePreprocessor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (values, states)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.items_parameters.formatters.colorize

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (paramStr, state, colorScheme)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.colorizedFormatParameter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (parameter, colorScheme)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.colorizedFullFormatParameter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (parameter, colorScheme)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.formatCriticalHitChance

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.items_parameters.formatters.formatModuleParamName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.formatNameColonValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nameStr, valueStr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.formatParamNameColonValueUnits

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (paramName, paramValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.formatParameter

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.formatParameterDelta

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.formatVehicleParamName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.formatters.getAllParametersTitles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (hiddenParams=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.getBonusIcon

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.getBonusIconRes

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.getCommonParam

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.getFormattedParamsList

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.getGroupPenaltyIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (parameter, comparator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.getMeasureParamName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, paramName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.getMeasureUnitsForParameter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, paramName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.getParameterBigIconPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (parameter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, User Interface

### gui.shared.items_parameters.formatters.getParameterSmallIconPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (parameter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, User Interface

### gui.shared.items_parameters.formatters.getPenaltyIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (penaltyId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.getPenaltyIconRes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (penaltyId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.getRelativeDiffParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (comparator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.getTitleParamName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vDescr, paramName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.getTypeOfCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.hasGroupPenalties

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (groupName, comparator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.i18n

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "makeString"
  ], 
  "bases": []
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.i18n.makeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.i18n"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.isDiffEnoughToDisplay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.isRelativeParameter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (paramName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.isRelativeParameterVisible

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (parameter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.isValidEmptyValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (paramName, paramValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.isValidKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.kpiFormatNoSignValue

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.kpiFormatValue

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.lzip

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]

Return a list of tuples, where each tuple contains the i-th element
from each of the argument sequences.  The returned list is truncated
in length to the length of the shortest argument sequence.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.makeString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.measureUnitsForParameter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (paramName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.needUseYohChassisRepairTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.formatters.packSituationalIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text, icon)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.param

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

relativeVisibility

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.round_py2_style

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.items_parameters.formatters.shotDispersionAnglePreprocessor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (values, states)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, User Interface, Platform and System Integration

### gui.shared.items_parameters.formatters.simplifiedDeltaParameter

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.unicode

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.decode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.decode([encoding[,errors]]) -> string or unicode

Decodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeDecodeError. Other possible values are 'ignore' and 'replace'
as well as any other name registered with codecs.register_error that is
able to handle UnicodeDecodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.encode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.encode([encoding[,errors]]) -> string or unicode

Encodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeEncodeError. Other possible values are 'ignore', 'replace' and
'xmlcharrefreplace' as well as any other name registered with
codecs.register_error that can handle UnicodeEncodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.endswith

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.endswith(suffix[, start[, end]]) -> bool

Return True if S ends with the specified suffix, False otherwise.
With optional start, test S beginning at that position.
With optional end, stop comparing S at that position.
suffix can also be a tuple of strings to try.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.find

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.find(sub [,start [,end]]) -> int

Return the lowest index in S where substring sub is found,
such that sub is contained within S[start:end].  Optional
arguments start and end are interpreted as in slice notation.

Return -1 on failure.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.istitle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.istitle() -> bool

Return True if S is a titlecased string and there is at least one
character in S, i.e. upper- and titlecase characters may only
follow uncased characters and lowercase characters only cased ones.
Return False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.rfind

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rfind(sub [,start [,end]]) -> int

Return the highest index in S where substring sub is found,
such that sub is contained within S[start:end].  Optional
arguments start and end are interpreted as in slice notation.

Return -1 on failure.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.rsplit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rsplit([sep [,maxsplit]]) -> list of strings

Return a list of the words in S, using sep as the
delimiter string, starting at the end of the string and
working to the front.  If maxsplit is given, at most maxsplit
splits are done. If sep is not specified, any whitespace string
is a separator.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.split

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.split([sep [,maxsplit]]) -> list of strings

Return a list of the words in S, using sep as the
delimiter string.  If maxsplit is given, at most maxsplit
splits are done. If sep is not specified or is None, any
whitespace string is a separator and empty strings are
removed from the result.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.startswith

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.startswith(prefix[, start[, end]]) -> bool

Return True if S starts with the specified prefix, False otherwise.
With optional start, test S beginning at that position.
With optional end, stop comparing S at that position.
prefix can also be a tuple of strings to try.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.strip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.strip([chars]) -> unicode

Return a copy of the string S with leading and trailing
whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.translate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.translate(table) -> unicode

Return a copy of the string S, where all characters have been mapped
through the given translation table, which must be a mapping of
Unicode ordinals to Unicode ordinals, Unicode strings or None.
Unmapped characters are left untouched. Characters mapped to None
are deleted.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** Localization and Text, User Interface

### gui.shared.items_parameters.formatters.unicode.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.unicode.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.formatters.zip

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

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

**Additional Topics:** User Interface

### gui.shared.items_parameters.formatters.zip.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.formatters.zip"
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.items_parameters.formatters.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.formatters.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.formatters.chain - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.chain.from_iterable (Runtime class dictionary)
- gui.shared.items_parameters.formatters.chain - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.chain.next (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getResource (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.RES_ICONS - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.shared.items_parameters.formatters.ChangeCondition - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.items_parameters.formatters.ChangeCondition - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.ChangeCondition._make (Runtime class dictionary)
- gui.shared.items_parameters.formatters.ChangeCondition - **DECLARES_PROPERTY** -> gui.shared.items_parameters.formatters.ChangeCondition.alternativeParameter (Runtime property descriptor)
- gui.shared.items_parameters.formatters.ChangeCondition - **DECLARES_PROPERTY** -> gui.shared.items_parameters.formatters.ChangeCondition.predicate (Runtime property descriptor)
- gui.shared.items_parameters.formatters.ChangeCondition - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.ChangeCondition._replace (Runtime class dictionary)
- gui.shared.items_parameters.formatters.ChangeCondition - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.ChangeCondition._asdict (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.upper (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.isnumeric (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.startswith (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.lstrip (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.rpartition (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.replace (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.isdigit (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.endswith (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.splitlines (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.expandtabs (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.strip (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.ljust (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.isdecimal (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.rjust (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.isalnum (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.rindex (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.capitalize (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.format (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.find (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.decode (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.isalpha (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.split (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.rstrip (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode._formatter_parser (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.translate (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.istitle (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.index (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.swapcase (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.islower (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.zfill (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.rsplit (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.encode (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.count (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.lower (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.join (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.center (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.partition (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.rfind (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.isspace (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode._formatter_field_name_split (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.title (Runtime class dictionary)
- gui.shared.items_parameters.formatters.unicode - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.unicode.isupper (Runtime class dictionary)
- gui.shared.items_parameters.formatters.BonusTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.formatters.CriticalHitChanceType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.shared.items_parameters.formatters.CriticalHitChanceType - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.CriticalHitChanceType._member_type_ (Runtime class dictionary)
- gui.shared.items_parameters.formatters.i18n - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.i18n.makeString (Runtime class dictionary)
- gui.shared.items_parameters.formatters.PARAM_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.formatters.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.header_level (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.browser_customtitle (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.nations (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.tank_params (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.datetime_months_full (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.contextmenu (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.tankmen (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.internetProviderTariff (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.denunciation (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.datetime_months (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.classesShort (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.loading_battletypes (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.internetProviderName (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.levels_roman (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.levels (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.datetime_months_short (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.header_vehicletype (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.shared.items_parameters.formatters.MENU - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.shared.items_parameters.formatters - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.items_parameters.formatters - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.shared.items_parameters.formatters.KPI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.formatters.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.formatters.KPI.name (Runtime property descriptor)
- gui.shared.items_parameters.formatters.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.formatters.KPI.vehicleTypes (Runtime property descriptor)
- gui.shared.items_parameters.formatters.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.formatters.KPI.type (Runtime property descriptor)
- gui.shared.items_parameters.formatters.KPI - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.shared.items_parameters.formatters.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.formatters.KPI.value (Runtime property descriptor)
- gui.shared.items_parameters.formatters.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.formatters.KPI.specValue (Runtime property descriptor)
- gui.shared.items_parameters.formatters.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.formatters.KPI.isDebuff (Runtime property descriptor)
- gui.shared.items_parameters.formatters.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.formatters.KPI.isPositive (Runtime property descriptor)
- gui.shared.items_parameters.formatters.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.formatters.KPI.situational (Runtime property descriptor)
- gui.shared.items_parameters.formatters.KPI - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.KPI.getDescriptionR (Runtime class dictionary)
- gui.shared.items_parameters.formatters.KPI - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.KPI.Type (Runtime class dictionary)
- gui.shared.items_parameters.formatters.KPI - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.KPI.Name (Runtime class dictionary)
- gui.shared.items_parameters.formatters - **IMPORTS** -> items.artefacts (Runtime module namespace reference)
- gui.shared.items_parameters.formatters.zip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.formatters.zip - **DECLARES_METHOD** -> gui.shared.items_parameters.formatters.zip.next (Runtime class dictionary)
- gui.shared.items_parameters.formatters.HANGAR_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.formatters - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.shared.items_parameters.formatters - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)