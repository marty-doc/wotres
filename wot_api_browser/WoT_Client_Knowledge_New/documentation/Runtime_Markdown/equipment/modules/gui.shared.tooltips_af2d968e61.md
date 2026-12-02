# gui.shared.tooltips

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.tooltips
- **Objects:** 115
- **Updated:** 2026-12-02 11:17:10

## Objects

### gui.shared.tooltips

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/tooltips/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 61, 
  "attribute_names": [
    "ACTION_TOOLTIPS_STATE", 
    "ACTION_TOOLTIPS_TYPE", 
    "CONST_CONTAINER", 
    "IItemsCache", 
    "LOG_CURRENT_EXCEPTION", 
    "R", 
    "SoftException", 
    "TOOLTIPS", 
    "TOOLTIP_COMPONENT", 
    "TOOLTIP_TYPE", 
    "ToolTipAttrCheckField", 
    "ToolTipAttrField", 
    "ToolTipBaseData", 
    "ToolTipData", 
    "ToolTipDataField", 
    "ToolTipMethodCheckField", 
    "ToolTipMethodField", 
    "ToolTipParameterField", 
    "UNKNOWN_VEHICLE_LEVEL", 
    "UnlockProps", 
    "WindowFlags", 
    "WindowImpl", 
    "WulfTooltipData", 
    "absolute_import", 
    "advanced", 
    "backport", 
    "builders", 
    "common", 
    "complex_formatters", 
    "consumables_panel", 
    "contexts", 
    "crew_book", 
    "dependency", 
    "dog_tags", 
    "efficiency", 
    "filter", 
    "formatters", 
    "g_techTreeDP", 
    "getComplexStatus", 
    "getComplexStatusWULF", 
    "getUnlockPrice", 
    "icons", 
    "makeString", 
    "module", 
    "personal_missions", 
    "sf_lobby", 
    "shell", 
    "stronghold", 
    "sys", 
    "typing", 
    "vehicle", 
    "vehicle_roles", 
    "vehicles", 
    "weakref"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.ACTION_TOOLTIPS_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "DISCOUNT", 
    "PENALTY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.ACTION_TOOLTIPS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AMMO", 
    "BOOSTER", 
    "CAMOUFLAGE", 
    "ECONOMICS", 
    "EMBLEMS", 
    "ITEM", 
    "RENT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.CONST_CONTAINER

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

**Additional Topics:** User Interface

### gui.shared.tooltips.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.tooltips.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.tooltips.R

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

### gui.shared.tooltips.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.tooltips.TOOLTIPS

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

**Additional Topics:** User Interface

### gui.shared.tooltips.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.tooltips.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication

### gui.shared.tooltips.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.tooltips.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.tooltips.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.tooltips.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.tooltips.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.tooltips.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.tooltips.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.tooltips.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.tooltips.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.tooltips.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.shared.tooltips.TOOLTIP_COMPONENT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "BADGE", 
    "BATTLE_PASS", 
    "BLUEPRINT", 
    "BOOSTER", 
    "CAROUSEL", 
    "CLAN_PROFILE", 
    "CONTACT", 
    "CREW", 
    "CREW_BOOK", 
    "CUSTOMIZATION", 
    "CYBER_SPORT_UNIT", 
    "DEMOUNT_KIT", 
    "EPIC_BATTLE", 
    "FINAL_STATISTIC", 
    "FORTIFICATIONS", 
    "FULL_STATS", 
    "HANGAR", 
    "HANGAR_TUTORIAL", 
    "INVENTORY", 
    "MENTOR_LICENSE", 
    "MODULE_INFO", 
    "PERSONAL_CASE", 
    "PROFILE", 
    "PROFILE_VEHICLE", 
    "RANK", 
    "RECERTIFICATION_FORM", 
    "RESEARCH", 
    "RESERVE", 
    "SESSION_STATS", 
    "SETTINGS", 
    "SHOP", 
    "TECH_CUSTOMIZATION", 
    "TECH_MAIN", 
    "TRADE_IN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Entities and Components

### gui.shared.tooltips.TOOLTIP_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ACHIEVEMENT_ATTR", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_SELECTOR_INFO", 
    "BATTLE_ROYALE_WIDGET_INFO", 
    "BLUEPRINTS", 
    "BOOSTER", 
    "CLAN_PROFILE", 
    "CONTACT", 
    "CONTROL", 
    "CREW_BOOK", 
    "CREW_BUNDLE", 
    "CREW_SKIN", 
    "CYBER_SPORT", 
    "DEMOUNT_KIT", 
    "EFFICIENCY", 
    "EPIC_BATTLE_GIFT_TOKEN", 
    "EPIC_QUESTS", 
    "EPIC_RANK_UNLOCK", 
    "EPIC_SKILL_INFO", 
    "EQUIPMENT", 
    "FAKE", 
    "FORTIFICATIONS", 
    "FRONTLINE", 
    "HANGAR_TUTORIAL", 
    "IGR", 
    "MAP", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_SELECTOR_INFO", 
    "MARATHON", 
    "MODULE", 
    "NOT_RECRUITED_TANKMAN", 
    "PRIVATE_QUESTS", 
    "QUESTS", 
    "RANKED_CALENDAR_DAY", 
    "RANKED_CALENDAR_DAY_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_RANK", 
    "RANKED_SELECTABLE_REWARD", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_STEP", 
    "RANKED_YEAR_REWARD", 
    "REFERRAL_PROGRAMM", 
    "RESERVE", 
    "SESSION_STATS", 
    "SHELL", 
    "SKILL", 
    "SPECIAL_TANKMAN", 
    "TANKMAN", 
    "TECH_CUSTOMIZATION", 
    "TRADE_IN_INFO", 
    "TRADE_IN_INFO_NOT_AVAILABLE", 
    "TRADE_IN_STATE_NOT_AVAILABLE", 
    "VEHICLE", 
    "VEHICLE_COLLECTOR", 
    "VEHICLE_ELITE_BONUS", 
    "VEHICLE_FILTER", 
    "VEHICLE_HISTORICAL_REFERENCE", 
    "VEH_CMP_CUSTOMIZATION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.ToolTipAttrCheckField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipAttrField"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.ToolTipAttrCheckField._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.ToolTipAttrCheckField"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.ToolTipAttrField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getItem", 
    "_getValue"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipDataField"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.ToolTipAttrField._getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.ToolTipAttrField"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.ToolTipAttrField._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.ToolTipAttrField"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.ToolTipBaseData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "app", 
    "buildToolTip", 
    "context", 
    "getDisplayableData", 
    "getType", 
    "isDynamic"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.ToolTipBaseData.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.ToolTipBaseData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.ToolTipBaseData.buildToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.ToolTipBaseData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.ToolTipBaseData.context

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.ToolTipBaseData"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.ToolTipBaseData.getDisplayableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.ToolTipBaseData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.ToolTipBaseData.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.ToolTipBaseData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.ToolTipBaseData.isDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.ToolTipBaseData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.ToolTipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getDisplayableData"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.ToolTipData.getDisplayableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.ToolTipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.ToolTipDataField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getValue", 
    "buildData", 
    "isAvailable"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.ToolTipDataField._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.ToolTipDataField"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.ToolTipDataField.buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.ToolTipDataField"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.ToolTipDataField.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.ToolTipDataField"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.ToolTipMethodCheckField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipMethodField"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.ToolTipMethodCheckField._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.ToolTipMethodCheckField"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.ToolTipMethodField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getItem", 
    "_getValue"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipDataField"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.ToolTipMethodField._getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.ToolTipMethodField"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.ToolTipMethodField._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.ToolTipMethodField"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.ToolTipParameterField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getParameterValue"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipDataField"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.ToolTipParameterField._getParameterValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.ToolTipParameterField"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.UNKNOWN_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.UnlockProps

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "makeTuple"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockProps"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.UnlockProps.makeTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.UnlockProps"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.WindowImpl"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.WindowImpl"
}

**Additional Topics:** User Interface, Python API and Object Model

### gui.shared.tooltips.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.WindowImpl"
}

**Additional Topics:** User Interface, Python API and Object Model

### gui.shared.tooltips.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.WindowImpl"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.WindowImpl"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.WindowImpl"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.WindowImpl"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.WindowImpl"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.WindowImpl"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.shared.tooltips.WulfTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "buildToolTip", 
    "getDisplayableData", 
    "getTooltipContent"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipData"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.WulfTooltipData.buildToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.WulfTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.WulfTooltipData.getDisplayableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.WulfTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.WulfTooltipData.getTooltipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.WulfTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.getComplexStatus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (statusKey, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.tooltips.getComplexStatusWULF

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (statusKey, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.tooltips.getUnlockPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.tooltips.makeString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.tooltips.sf_lobby

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.tooltips.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.level (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.shared.tooltips - **IMPORTS** -> gui.shared.tooltips.module (Runtime module namespace reference)
- gui.shared.tooltips.ToolTipData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.ToolTipData - **DECLARES_METHOD** -> gui.shared.tooltips.ToolTipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips - **IMPORTS** -> gui.shared.tooltips.crew_book (Runtime module namespace reference)
- gui.shared.tooltips.ToolTipBaseData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.ToolTipBaseData - **DECLARES_METHOD** -> gui.shared.tooltips.ToolTipBaseData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.ToolTipBaseData - **DECLARES_PROPERTY** -> gui.shared.tooltips.ToolTipBaseData.app (Runtime property descriptor)
- gui.shared.tooltips.ToolTipBaseData - **DECLARES_METHOD** -> gui.shared.tooltips.ToolTipBaseData.getType (Runtime class dictionary)
- gui.shared.tooltips.ToolTipBaseData - **DECLARES_METHOD** -> gui.shared.tooltips.ToolTipBaseData.buildToolTip (Runtime class dictionary)
- gui.shared.tooltips.ToolTipBaseData - **DECLARES_PROPERTY** -> gui.shared.tooltips.ToolTipBaseData.context (Runtime property descriptor)
- gui.shared.tooltips.ToolTipBaseData - **DECLARES_METHOD** -> gui.shared.tooltips.ToolTipBaseData.isDynamic (Runtime class dictionary)
- gui.shared.tooltips.ToolTipDataField - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.ToolTipDataField - **DECLARES_METHOD** -> gui.shared.tooltips.ToolTipDataField.buildData (Runtime class dictionary)
- gui.shared.tooltips.ToolTipDataField - **DECLARES_METHOD** -> gui.shared.tooltips.ToolTipDataField._getValue (Runtime class dictionary)
- gui.shared.tooltips.ToolTipDataField - **DECLARES_PROPERTY** -> gui.shared.tooltips.ToolTipDataField.isAvailable (Runtime property descriptor)
- gui.shared.tooltips.WulfTooltipData - **INHERITS** -> gui.shared.tooltips.ToolTipData (Runtime class __bases__)
- gui.shared.tooltips.WulfTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.WulfTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.WulfTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.WulfTooltipData.getTooltipContent (Runtime class dictionary)
- gui.shared.tooltips.WulfTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.WulfTooltipData.buildToolTip (Runtime class dictionary)
- gui.shared.tooltips - **IMPORTS** -> gui.shared.tooltips.dog_tags (Runtime module namespace reference)
- gui.shared.tooltips - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.tooltips - **IMPORTS** -> gui.shared.tooltips.vehicle_roles (Runtime module namespace reference)
- gui.shared.tooltips.TOOLTIP_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips - **IMPORTS** -> gui.shared.tooltips.filter (Runtime module namespace reference)
- gui.shared.tooltips.sf_lobby - **INHERITS** -> gui.app_loader.decorators.app_getter (Runtime class __bases__)
- gui.shared.tooltips - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.shared.tooltips.ToolTipMethodField - **INHERITS** -> gui.shared.tooltips.ToolTipDataField (Runtime class __bases__)
- gui.shared.tooltips.ToolTipMethodField - **DECLARES_METHOD** -> gui.shared.tooltips.ToolTipMethodField._getItem (Runtime class dictionary)
- gui.shared.tooltips.ToolTipMethodField - **DECLARES_METHOD** -> gui.shared.tooltips.ToolTipMethodField._getValue (Runtime class dictionary)
- gui.shared.tooltips.ToolTipMethodCheckField - **INHERITS** -> gui.shared.tooltips.ToolTipMethodField (Runtime class __bases__)
- gui.shared.tooltips.ToolTipMethodCheckField - **DECLARES_METHOD** -> gui.shared.tooltips.ToolTipMethodCheckField._getValue (Runtime class dictionary)
- gui.shared.tooltips - **IMPORTS** -> gui.shared.tooltips.vehicle (Runtime module namespace reference)
- gui.shared.tooltips - **IMPORTS** -> gui.shared.tooltips.advanced (Runtime module namespace reference)
- gui.shared.tooltips - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.tooltips.ToolTipAttrField - **INHERITS** -> gui.shared.tooltips.ToolTipDataField (Runtime class __bases__)
- gui.shared.tooltips.ToolTipAttrField - **DECLARES_METHOD** -> gui.shared.tooltips.ToolTipAttrField._getItem (Runtime class dictionary)
- gui.shared.tooltips.ToolTipAttrField - **DECLARES_METHOD** -> gui.shared.tooltips.ToolTipAttrField._getValue (Runtime class dictionary)
- gui.shared.tooltips - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.tooltips - **IMPORTS** -> gui.shared.tooltips.shell (Runtime module namespace reference)
- gui.shared.tooltips.ACTION_TOOLTIPS_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips - **IMPORTS** -> sys (Runtime module namespace reference)
- gui.shared.tooltips - **IMPORTS** -> gui.shared.tooltips.efficiency (Runtime module namespace reference)
- gui.shared.tooltips.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.tooltips.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.tooltips.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.IItemsCache.items (Runtime property descriptor)
- gui.shared.tooltips.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.tooltips.IItemsCache - **DECLARES_METHOD** -> gui.shared.tooltips.IItemsCache.update (Runtime class dictionary)
- gui.shared.tooltips.IItemsCache - **DECLARES_METHOD** -> gui.shared.tooltips.IItemsCache.fini (Runtime class dictionary)
- gui.shared.tooltips.IItemsCache - **DECLARES_METHOD** -> gui.shared.tooltips.IItemsCache.init (Runtime class dictionary)
- gui.shared.tooltips.IItemsCache - **DECLARES_METHOD** -> gui.shared.tooltips.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.tooltips.ToolTipAttrCheckField - **INHERITS** -> gui.shared.tooltips.ToolTipAttrField (Runtime class __bases__)
- gui.shared.tooltips.ToolTipAttrCheckField - **DECLARES_METHOD** -> gui.shared.tooltips.ToolTipAttrCheckField._getValue (Runtime class dictionary)
- gui.shared.tooltips.ACTION_TOOLTIPS_STATE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.UnlockProps - **INHERITS** -> gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockProps (Runtime class __bases__)
- gui.shared.tooltips.UnlockProps - **DECLARES_METHOD** -> gui.shared.tooltips.UnlockProps.makeTuple (Runtime class dictionary)
- gui.shared.tooltips.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.shared.tooltips - **IMPORTS** -> gui.shared.tooltips.complex_formatters (Runtime module namespace reference)
- gui.shared.tooltips - **IMPORTS** -> gui.shared.tooltips.stronghold (Runtime module namespace reference)
- gui.shared.tooltips.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.tooltips.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.shared.tooltips.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.tooltips.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.shared.tooltips.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.tooltips.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.shared.tooltips.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.tooltips.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.shared.tooltips.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.tooltips.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.shared.tooltips.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.tooltips.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.shared.tooltips.ToolTipParameterField - **INHERITS** -> gui.shared.tooltips.ToolTipDataField (Runtime class __bases__)
- gui.shared.tooltips.ToolTipParameterField - **DECLARES_METHOD** -> gui.shared.tooltips.ToolTipParameterField._getParameterValue (Runtime class dictionary)
- gui.shared.tooltips.TOOLTIP_COMPONENT - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.shared.tooltips - **IMPORTS** -> gui.shared.tooltips.consumables_panel (Runtime module namespace reference)
- gui.shared.tooltips - **IMPORTS** -> gui.shared.tooltips.formatters (Runtime module namespace reference)
- gui.shared.tooltips - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.shared.tooltips - **IMPORTS** -> gui.shared.tooltips.contexts (Runtime module namespace reference)
- gui.shared.tooltips - **IMPORTS** -> gui.shared.tooltips.personal_missions (Runtime module namespace reference)
- gui.shared.tooltips - **IMPORTS** -> gui.shared.tooltips.common (Runtime module namespace reference)
- gui.shared.tooltips.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.shared.tooltips.WindowImpl - **DECLARES_METHOD** -> gui.shared.tooltips.WindowImpl._onClosed (Runtime class dictionary)
- gui.shared.tooltips.WindowImpl - **DECLARES_METHOD** -> gui.shared.tooltips.WindowImpl._onMinimize (Runtime class dictionary)
- gui.shared.tooltips.WindowImpl - **DECLARES_METHOD** -> gui.shared.tooltips.WindowImpl.center (Runtime class dictionary)
- gui.shared.tooltips.WindowImpl - **DECLARES_PROPERTY** -> gui.shared.tooltips.WindowImpl.area (Runtime property descriptor)
- gui.shared.tooltips.WindowImpl - **DECLARES_METHOD** -> gui.shared.tooltips.WindowImpl.move (Runtime class dictionary)
- gui.shared.tooltips.WindowImpl - **DECLARES_METHOD** -> gui.shared.tooltips.WindowImpl.cascade (Runtime class dictionary)
- gui.shared.tooltips.WindowImpl - **DECLARES_METHOD** -> gui.shared.tooltips.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.shared.tooltips.WindowImpl - **DECLARES_PROPERTY** -> gui.shared.tooltips.WindowImpl.windowModel (Runtime property descriptor)
- gui.shared.tooltips.WindowImpl - **DECLARES_METHOD** -> gui.shared.tooltips.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.shared.tooltips - **IMPORTS** -> gui.shared.tooltips.builders (Runtime module namespace reference)