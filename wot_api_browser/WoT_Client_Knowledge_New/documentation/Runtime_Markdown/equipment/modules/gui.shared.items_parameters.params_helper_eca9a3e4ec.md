# gui.shared.items_parameters.params_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.items_parameters.params_helper
- **Objects:** 151
- **Updated:** 2026-12-02 11:17:05

## Objects

### gui.shared.items_parameters.params_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/items_parameters/params_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 115, 
  "attribute_names": [
    "AUTO_RELOAD_PROP_NAME", 
    "AUTO_SHOOT_CLIP_FIRE_RATE", 
    "AVG_DAMAGE_PER_SECOND", 
    "BURST_FIRE_RATE", 
    "CHASSIS_REPAIR_TIME", 
    "CONDITIONAL_BONUSES", 
    "CONTINUOUS_SHOTS_PER_MINUTE", 
    "CREW_MASTERY_BONUSES", 
    "DUAL_ACCURACY_COOLING_DELAY", 
    "DUAL_GUN_CHARGE_TIME", 
    "EXTRA_ARMOR_PARAMS", 
    "EXTRA_CAMOUFLAGE_PARAMS", 
    "EXTRA_MOBILITY_PARAMS", 
    "EXTRA_PARAMS_GROUP", 
    "EXTRA_POWER_PARAMS", 
    "EXTRA_VISIBILITY_PARAMS", 
    "GUI_ITEM_TYPE", 
    "GUI_SETTINGS", 
    "HANGAR_ALIASES", 
    "HIDDEN_PARAM_DEFAULTS", 
    "IGuiItemsFactory", 
    "ITEM_TYPES", 
    "ItemsComparator", 
    "KPI", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "MAX_RELATIVE_VALUE", 
    "MAX_STEERING_LOCK_ANGLE", 
    "NORMALIZATION_ANGLE", 
    "PARAMS_GROUPS", 
    "PARAM_STATE", 
    "RELATIVE_ARMOR_PARAMS", 
    "RELATIVE_CAMOUFLAGE_PARAMS", 
    "RELATIVE_MOBILITY_PARAMS", 
    "RELATIVE_PARAMS", 
    "RELATIVE_POWER_PARAMS", 
    "RELATIVE_VISIBILITY_PARAMS", 
    "ROCKET_ACCELERATION_ENGINE_POWER", 
    "ROCKET_ACCELERATION_REUSE_AND_DURATION", 
    "ROCKET_ACCELERATION_SPEED_LIMITS", 
    "SHELL_LOADING_TIME_PROP_NAME", 
    "SHOT_DISPERSION_ANGLE", 
    "SimplifiedBarVO", 
    "TEMPERATURE_AVG_DAMAGE_PER_MINUTE", 
    "TEMPERATURE_RELOAD_TIME", 
    "TURBOSHAFT_ENGINE_POWER", 
    "TURBOSHAFT_INVISIBILITY_MOVING_FACTOR", 
    "TURBOSHAFT_INVISIBILITY_STILL_FACTOR", 
    "TURBOSHAFT_SPEED_MODE_SPEED", 
    "TURBOSHAFT_SWITCH_TIME", 
    "TWIN_GUN_SWITCH_FIRE_MODE_TIME", 
    "TWIN_GUN_TOP_SPEED", 
    "VehParamsBaseGenerator", 
    "VehiclesComparator", 
    "WHEELED_SPEED_MODE_SPEED", 
    "_ITEM_TYPE_HANDLERS", 
    "_PARAMS_WITH_AVAILABLE_ZERO_VALUES", 
    "_STATE_TO_HIGHLIGHT", 
    "_getIdealCrewVehicle", 
    "_getParamsProvider", 
    "absolute_import", 
    "artifactComparator", 
    "artifactRemovedComparator", 
    "camouflageComparator", 
    "chain", 
    "copy", 
    "dependency", 
    "findFirst", 
    "first", 
    "g_paramsCache", 
    "get", 
    "getBasicShell", 
    "getCommonParam", 
    "getCompatibles", 
    "getGroupBonuses", 
    "getParameters", 
    "getSiegeDescrShot", 
    "getSituationalParams", 
    "getSkillsDiff", 
    "hasGroupPenalties", 
    "hasNegativeEffect", 
    "hasPositiveEffect", 
    "hasSituationalEffect", 
    "isAppropriateVehicle", 
    "isSituationalBonus", 
    "isValidEmptyValue", 
    "itemOnVehicleComparator", 
    "itemsComparator", 
    "itervalues", 
    "lackVehicleSteeringAngles", 
    "module_params", 
    "params", 
    "postProgressionVehiclesComparator", 
    "previewNoSkillsVehiclesComparator", 
    "previewVehiclesComparator", 
    "range", 
    "shellComparator", 
    "shellModesComparator", 
    "shellOnVehicleComparator", 
    "shell_params", 
    "similarCrewComparator", 
    "skillOnSimilarCrewComparator", 
    "tankSetupVehiclesComparator", 
    "typing", 
    "updateCrewBonus", 
    "vehicles", 
    "vehiclesComparator"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.AUTO_RELOAD_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

autoReloadTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.AUTO_SHOOT_CLIP_FIRE_RATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

autoShootClipFireRate

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.AVG_DAMAGE_PER_SECOND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

avgDamagePerSecond

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.items_parameters.params_helper.BURST_FIRE_RATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

burstFireRate

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.CHASSIS_REPAIR_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

chassisRepairTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.params_helper.CONTINUOUS_SHOTS_PER_MINUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

continuousShotsPerMinute

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.DUAL_ACCURACY_COOLING_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dualAccuracyCoolingDelay

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, User Interface, Timers and Scheduling

### gui.shared.items_parameters.params_helper.DUAL_GUN_CHARGE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

chargeTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.GUI_SETTINGS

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

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.items_parameters.params_helper.HANGAR_ALIASES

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

### gui.shared.items_parameters.params_helper.IGuiItemsFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCustomization", 
    "createEquipment", 
    "createGuiItem", 
    "createGuiItemFromCompactDescr", 
    "createGuiItemsOfSameType", 
    "createLootBox", 
    "createModuleMechanicItem", 
    "createOptionalDevice", 
    "createOutfit", 
    "createShell", 
    "createTankman", 
    "createTankmanDossier", 
    "createVehPostProgression", 
    "createVehicle", 
    "createVehicleChassis", 
    "createVehicleDossier", 
    "createVehicleEngine", 
    "createVehicleFuelTank", 
    "createVehicleGun", 
    "createVehicleMechanicItem", 
    "createVehicleRadio", 
    "createVehicleTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createAccountDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createBadge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createEquipment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createGuiItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createGuiItemFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createGuiItemsOfSameType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBoxID, lootBoxConfig, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createModuleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, itemType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory"
}

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createShell

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createTankman

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createTankmanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, state, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleChassis

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleEngine

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleFuelTank

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleRadio

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.shared.items_parameters.params_helper.ITEM_TYPES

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

### gui.shared.items_parameters.params_helper.ItemsComparator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getPenaltiesAndBonuses", 
    "getAllDifferentParams", 
    "getExtendedData", 
    "getPenalties"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.ItemsComparator._getPenaltiesAndBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.ItemsComparator"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.ItemsComparator.getAllDifferentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.ItemsComparator"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.ItemsComparator.getExtendedData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.ItemsComparator"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.params_helper.ItemsComparator.getPenalties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.ItemsComparator"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.KPI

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

### gui.shared.items_parameters.params_helper.KPI.Name

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.KPI.Type

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.KPI.getDescriptionR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.KPI.getLongDescriptionR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.KPI.isDebuff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_helper.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.KPI.isPositive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_helper.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.KPI.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_helper.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.KPI.situational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_helper.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.KPI.specValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_helper.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.KPI.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_helper.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.KPI.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_helper.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.KPI.vehicleTypes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_helper.KPI"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params_helper.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.items_parameters.params_helper.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.items_parameters.params_helper.MAX_RELATIVE_VALUE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.MAX_STEERING_LOCK_ANGLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

maxSteeringLockAngle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.NORMALIZATION_ANGLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

normalizationAngle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Penetration and Ricochets

### gui.shared.items_parameters.params_helper.PARAM_STATE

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

### gui.shared.items_parameters.params_helper.ROCKET_ACCELERATION_ENGINE_POWER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rocketAccelerationEnginePower

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.params_helper.ROCKET_ACCELERATION_REUSE_AND_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rocketAccelerationReuseAndDuration

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.params_helper.ROCKET_ACCELERATION_SPEED_LIMITS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rocketAccelerationSpeedLimits

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicle Physics and Movement, User Interface

### gui.shared.items_parameters.params_helper.SHELL_LOADING_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shellLoadingTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.params_helper.SHOT_DISPERSION_ANGLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shotDispersionAngle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.shared.items_parameters.params_helper.SimplifiedBarVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.TEMPERATURE_AVG_DAMAGE_PER_MINUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

temperatureAvgDamagePerMinute

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.items_parameters.params_helper.TEMPERATURE_RELOAD_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

temperatureReloadTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.TURBOSHAFT_ENGINE_POWER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftEnginePower

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.TURBOSHAFT_INVISIBILITY_MOVING_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftInvisibilityMovingFactor

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Detection and Visibility, User Interface

### gui.shared.items_parameters.params_helper.TURBOSHAFT_INVISIBILITY_STILL_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftInvisibilityStillFactor

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Detection and Visibility, User Interface

### gui.shared.items_parameters.params_helper.TURBOSHAFT_SPEED_MODE_SPEED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftSpeedModeSpeed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.params_helper.TURBOSHAFT_SWITCH_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftSwitchTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.TWIN_GUN_SWITCH_FIRE_MODE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

twinGunSwitchFireModeTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.items_parameters.params_helper.TWIN_GUN_TOP_SPEED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

twinGunTopSpeed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.params_helper.VehParamsBaseGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_getExtraParams", 
    "_getHighlightType", 
    "_isExtraParamEnabled", 
    "_isHiddenBooster", 
    "_makeAdvancedParamVO", 
    "_makeExtraAdditionalBlock", 
    "_makeExtraParamVO", 
    "_makeLineSeparator", 
    "_makeSeparator", 
    "_makeSimpleParamBottomVO", 
    "_makeSimpleParamHeaderVO", 
    "getFormattedParams", 
    "processDiffParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._getExtraParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, comparator, groupName, diffParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.VehParamsBaseGenerator"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._getHighlightType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, comparator, paramName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.VehParamsBaseGenerator"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._isExtraParamEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.VehParamsBaseGenerator"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._isHiddenBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, extraParamName, paramValue, installedBoosters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.VehParamsBaseGenerator"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._makeAdvancedParamVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, param, parentID, highlight)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.VehParamsBaseGenerator"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._makeExtraAdditionalBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramID, parentID, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.VehParamsBaseGenerator"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._makeExtraParamVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, param, parentID, highlight)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.VehParamsBaseGenerator"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._makeLineSeparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.VehParamsBaseGenerator"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._makeSeparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.VehParamsBaseGenerator"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._makeSimpleParamBottomVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.VehParamsBaseGenerator"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._makeSimpleParamHeaderVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, param, isOpen, comparator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.VehParamsBaseGenerator"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.VehParamsBaseGenerator.getFormattedParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.VehParamsBaseGenerator"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.VehParamsBaseGenerator.processDiffParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.VehParamsBaseGenerator"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.items_parameters.params_helper.VehiclesComparator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_VehiclesComparator__getConditionalBonuses", 
    "_VehiclesComparator__getCurrentParamBonuses", 
    "_VehiclesComparator__getPossibleParamBonuses", 
    "_VehiclesComparator__getUnmatchedDependency", 
    "_getPenaltiesAndBonuses", 
    "getExtendedData", 
    "getPenalties", 
    "hasBonusOfType"
  ], 
  "bases": [
    "gui.shared.items_parameters.comparator.ItemsComparator"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params_helper.VehiclesComparator._VehiclesComparator__getConditionalBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName, possibleBonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.VehiclesComparator"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params_helper.VehiclesComparator._VehiclesComparator__getCurrentParamBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName, possibleBonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.VehiclesComparator"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params_helper.VehiclesComparator._VehiclesComparator__getPossibleParamBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.VehiclesComparator"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params_helper.VehiclesComparator._VehiclesComparator__getUnmatchedDependency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName, activeBonuses, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.VehiclesComparator"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params_helper.VehiclesComparator._getPenaltiesAndBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.VehiclesComparator"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params_helper.VehiclesComparator.getExtendedData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.VehiclesComparator"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.items_parameters.params_helper.VehiclesComparator.getPenalties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.VehiclesComparator"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params_helper.VehiclesComparator.hasBonusOfType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bnsType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.VehiclesComparator"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params_helper.WHEELED_SPEED_MODE_SPEED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wheeledSpeedModeSpeed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.params_helper._getIdealCrewVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.items_parameters.params_helper._getParamsProvider

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.artifactComparator

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.artifactRemovedComparator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, item, slotIdx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.camouflageComparator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, User Interface

### gui.shared.items_parameters.params_helper.chain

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

### gui.shared.items_parameters.params_helper.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.chain"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.chain"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.get

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.getBasicShell

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.params_helper.getCommonParam

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.getCompatibles

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.getGroupBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (groupName, comparator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.getParameters

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.getSiegeDescrShot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vDescr, shell)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.getSituationalParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skillNames)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.getSkillsDiff

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (comparableVehicle, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.items_parameters.params_helper.hasGroupPenalties

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (groupName, comparator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.hasNegativeEffect

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (groupName, comparator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, User Interface

### gui.shared.items_parameters.params_helper.hasPositiveEffect

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (groupName, comparator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, User Interface

### gui.shared.items_parameters.params_helper.hasSituationalEffect

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (groupName, comparator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, User Interface

### gui.shared.items_parameters.params_helper.isAppropriateVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusName, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params_helper.isSituationalBonus

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.isValidEmptyValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (paramName, paramValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.itemOnVehicleComparator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params_helper.itemsComparator

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.lackVehicleSteeringAngles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currentVehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params_helper.postProgressionVehiclesComparator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (comparableVehicle, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.items_parameters.params_helper.previewNoSkillsVehiclesComparator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (comparableVehicle, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Crew and Skills, Vehicles

### gui.shared.items_parameters.params_helper.previewVehiclesComparator

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params_helper.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.range"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.range"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_helper.range"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_helper.range"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_helper.range"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_helper.range"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_helper.shellComparator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (shell, vDescriptor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.params_helper.shellModesComparator

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface

### gui.shared.items_parameters.params_helper.shellOnVehicleComparator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (shell, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.items_parameters.params_helper.similarCrewComparator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.items_parameters.params_helper.skillOnSimilarCrewComparator

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.items_parameters.params_helper.tankSetupVehiclesComparator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (comparableVehicle, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.items_parameters.params_helper.updateCrewBonus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.items_parameters.params_helper.vehiclesComparator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (comparableVehicle, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.shared.items_parameters.params_helper.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params_helper.chain - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.chain.from_iterable (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.chain - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.chain.next (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.KPI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params_helper.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_helper.KPI.name (Runtime property descriptor)
- gui.shared.items_parameters.params_helper.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_helper.KPI.vehicleTypes (Runtime property descriptor)
- gui.shared.items_parameters.params_helper.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_helper.KPI.type (Runtime property descriptor)
- gui.shared.items_parameters.params_helper.KPI - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_helper.KPI.value (Runtime property descriptor)
- gui.shared.items_parameters.params_helper.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_helper.KPI.specValue (Runtime property descriptor)
- gui.shared.items_parameters.params_helper.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_helper.KPI.isDebuff (Runtime property descriptor)
- gui.shared.items_parameters.params_helper.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_helper.KPI.isPositive (Runtime property descriptor)
- gui.shared.items_parameters.params_helper.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_helper.KPI.situational (Runtime property descriptor)
- gui.shared.items_parameters.params_helper.KPI - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.KPI.getDescriptionR (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.KPI - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.KPI.Type (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.KPI - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.KPI.Name (Runtime class dictionary)
- gui.shared.items_parameters.params_helper - **IMPORTS** -> gui.shared.items_parameters.params (Runtime module namespace reference)
- gui.shared.items_parameters.params_helper - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.items_parameters.params_helper - **IMPORTS** -> gui.shared.items_parameters.module_params (Runtime module namespace reference)
- gui.shared.items_parameters.params_helper - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.shared.items_parameters.params_helper - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.shared.items_parameters.params_helper - **IMPORTS** -> copy (Runtime module namespace reference)
- gui.shared.items_parameters.params_helper.PARAM_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params_helper.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.items_parameters.params_helper - **IMPORTS** -> gui.shared.items_parameters.shell_params (Runtime module namespace reference)
- gui.shared.items_parameters.params_helper.SimplifiedBarVO - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.items_parameters.params_helper.VehiclesComparator - **INHERITS** -> gui.shared.items_parameters.comparator.ItemsComparator (Runtime class __bases__)
- gui.shared.items_parameters.params_helper.VehiclesComparator - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.VehiclesComparator._VehiclesComparator__getConditionalBonuses (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehiclesComparator - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.VehiclesComparator._VehiclesComparator__getUnmatchedDependency (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehiclesComparator - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.VehiclesComparator.getExtendedData (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehiclesComparator - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.VehiclesComparator.getPenalties (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehiclesComparator - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.VehiclesComparator._getPenaltiesAndBonuses (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehiclesComparator - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.VehiclesComparator.hasBonusOfType (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehiclesComparator - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.VehiclesComparator._VehiclesComparator__getPossibleParamBonuses (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehiclesComparator - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.VehiclesComparator._VehiclesComparator__getCurrentParamBonuses (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehParamsBaseGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params_helper.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.VehParamsBaseGenerator.processDiffParams (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._isHiddenBooster (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._getHighlightType (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._makeSimpleParamHeaderVO (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._makeSimpleParamBottomVO (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._getExtraParams (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._makeSeparator (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._makeExtraParamVO (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._makeLineSeparator (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.VehParamsBaseGenerator.getFormattedParams (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._makeAdvancedParamVO (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._makeExtraAdditionalBlock (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehParamsBaseGenerator - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._isExtraParamEnabled (Runtime class dictionary)
- gui.shared.items_parameters.params_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.items_parameters.params_helper - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.HANGAR_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params_helper.ItemsComparator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params_helper.ItemsComparator - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.ItemsComparator.getAllDifferentParams (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.ItemsComparator - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.ItemsComparator.getExtendedData (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.ItemsComparator - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.ItemsComparator.getPenalties (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.ItemsComparator - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.ItemsComparator._getPenaltiesAndBonuses (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- gui.shared.items_parameters.params_helper.range - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.range.count (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.range - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.range.index (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.range - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_helper.range.stop (Runtime property descriptor)
- gui.shared.items_parameters.params_helper.range - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_helper.range.start (Runtime property descriptor)
- gui.shared.items_parameters.params_helper.range - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_helper.range.step (Runtime property descriptor)
- gui.shared.items_parameters.params_helper.range - **DECLARES_METHOD** -> gui.shared.items_parameters.params_helper.range._newrange__getitem_slice (Runtime class dictionary)