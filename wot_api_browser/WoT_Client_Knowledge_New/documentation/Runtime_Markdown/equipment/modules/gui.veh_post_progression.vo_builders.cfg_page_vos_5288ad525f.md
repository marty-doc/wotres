# gui.veh_post_progression.vo_builders.cfg_page_vos

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.veh_post_progression.vo_builders.cfg_page_vos
- **Objects:** 77
- **Updated:** 2026-12-02 11:17:47

## Objects

### gui.veh_post_progression.vo_builders.cfg_page_vos

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/veh_post_progression/vo_builders/cfg_page_vos.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "CONTEXT_MENU_HANDLER_TYPE", 
    "IVehicleComparisonBasket", 
    "R", 
    "TOOLTIPS", 
    "VIEW_ALIAS", 
    "_DEMOUNT_VISIBILITY_COUNT", 
    "_getButtonsVO", 
    "backport", 
    "dependency", 
    "getBaseButtonsVO", 
    "getBaseDataVO", 
    "getBaseTitleVO", 
    "getDataVO", 
    "getTitleVO", 
    "getTypeBigIconPath", 
    "icons", 
    "int2roman", 
    "resolveStateTooltip", 
    "text_styles", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.CONTEXT_MENU_HANDLER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "BASE_CLAN", 
    "BASE_USER", 
    "BATTLE_RESULTS_USER", 
    "BATTLE_ROYALE_VEHICLE", 
    "BLUEPRINT_VEHICLE", 
    "BR_BATTLE_RESULT_CONTEXT_MENU", 
    "CHANNEL_LIST", 
    "COMP_LEADERBOARD_USER", 
    "CONTACTS_GROUP", 
    "CREW_MEMBER", 
    "CREW_TANKMAN", 
    "CUSTOMIZATION_ITEM", 
    "CUSTOM_USER", 
    "FORT_BUILDING", 
    "PLAYER_CONTACTS", 
    "POST_PROGRESSION_VEHICLE", 
    "PREBATTLE_USER", 
    "PROFILE_VEHICLE", 
    "QT_CREW_MEMBER", 
    "RESEARCH_ITEM", 
    "RESEARCH_VEHICLE", 
    "SHOP", 
    "STORAGE_BLUEPRINTS_ITEM", 
    "STORAGE_BONS_ITEM", 
    "STORAGE_CREW_BOOKS_ITEM", 
    "STORAGE_CREW_BOOKS_NO_SALE_ITEM", 
    "STORAGE_CUSTOMZIZATION_ITEM", 
    "STORAGE_DEMOUNT_KIT_ITEM", 
    "STORAGE_EQUIPMENT_ITEM", 
    "STORAGE_FOR_SELL_ITEM", 
    "STORAGE_MENTORING_LICENSE_ITEM", 
    "STORAGE_MODULES_SHELLS_ITEM", 
    "STORAGE_OPTIONAL_DEVICE_ITEM", 
    "STORAGE_OPTIONAL_MODERNIZED_DEVICE_ITEM", 
    "STORAGE_RECERTIFICATION_FORM_ITEM", 
    "STORAGE_VEHICLES_REGULAR_ITEM", 
    "STORAGE_VEHICLES_RENTED_ITEM", 
    "STORAGE_VEHICLES_RESTORE_ITEM", 
    "STORE_VEHICLE", 
    "STRONGHOLD_USER", 
    "TANK_SETUP_BATTLE_ABILITY_ITEM", 
    "TANK_SETUP_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_BATTLE_BOOSTER_ITEM", 
    "TANK_SETUP_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_CONSUMABLE_ITEM", 
    "TANK_SETUP_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_HANGAR_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_HANGAR_SHELL_SLOT", 
    "TANK_SETUP_MODULE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_SHELL_ITEM", 
    "TANK_SETUP_SHELL_SLOT", 
    "TECHNICAL_MAINTENANCE", 
    "UNIT_USER", 
    "VEHICLE", 
    "VEH_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.addVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.addVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.applyNewParameters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.cloneVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.getVehicleAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.getVehiclesCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.getVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.isFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.isReadyToAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.maxVehiclesToCompare

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.removeAllVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.removeVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.revertVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.writeCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.vo_builders.cfg_page_vos.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Progression and Economy, Resources and Configuration

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "ANONYMIZER_TEAMSTATS_BODY", 
    "ANONYMIZER_TEAMSTATS_HEADER", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_ATTENTION", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_BODY", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_HEADER", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_ATTENTION", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_BODY", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_HEADER", 
    "AWARDITEM_ABILITYTOKEN_BODY", 
    "AWARDITEM_ABILITYTOKEN_HEADER", 
    "AWARDITEM_ADDITIONAL_BONUSES_BODY", 
    "AWARDITEM_ADDITIONAL_BONUSES_HEADER", 
    "AWARDITEM_ALL_BODY_ENUM", 
    "AWARDITEM_ALL_HEADER_ENUM", 
    "AWARDITEM_ATTENDANCE_REWARD_BODY", 
    "AWARDITEM_ATTENDANCE_REWARD_HEADER", 
    "AWARDITEM_BADGES_BODY", 
    "AWARDITEM_BADGES_HEADER", 
    "AWARDITEM_BATTLETOKEN_DESCRIPTION", 
    "AWARDITEM_BATTLETOKEN_ONE_BODY", 
    "AWARDITEM_BATTLETOKEN_ONE_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_BODY", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_LINE", 
    "AWARDITEM_BATTLE_BONUSES_BODY", 
    "AWARDITEM_BATTLE_BONUSES_HEADER", 
    "AWARDITEM_BERTHS_BODY", 
    "AWARDITEM_BERTHS_HEADER", 
    "AWARDITEM_BPCOIN", 
    "AWARDITEM_BPCOIN_BODY", 
    "AWARDITEM_BPCOIN_HEADER", 
    "AWARDITEM_BPTALER_BODY", 
    "AWARDITEM_BPTALER_HEADER", 
    "AWARDITEM_BRCOIN_BODY", 
    "AWARDITEM_BRCOIN_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_HEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy, Social Features and Communication

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** Ballistics and Shells, User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### gui.veh_post_progression.vo_builders.cfg_page_vos.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos._DEMOUNT_VISIBILITY_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Detection and Visibility, User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos._getButtonsVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.getBaseButtonsVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.getBaseDataVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.getBaseTitleVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.getDataVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, freeExp, goToVehicleAllowed)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.getTitleVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.getTypeBigIconPath

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.cfg_page_vos.resolveStateTooltip

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.level (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.veh_post_progression.vo_builders.cfg_page_vos.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.veh_post_progression.vo_builders.cfg_page_vos - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.veh_post_progression.vo_builders.cfg_page_vos - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.veh_post_progression.vo_builders.cfg_page_vos.CONTEXT_MENU_HANDLER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.vo_builders.cfg_page_vos.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.veh_post_progression.vo_builders.cfg_page_vos - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.veh_post_progression.vo_builders.cfg_page_vos - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.veh_post_progression.vo_builders.cfg_page_vos - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)