# gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper
- **Objects:** 273
- **Updated:** 2026-12-02 11:02:31

## Objects

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/crew_tab_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "CrewConstants", 
    "GIRL_EMPTY", 
    "ItemPackType", 
    "MAX_SKILL_LEVEL", 
    "NEW_SKILL_ICON", 
    "NO_TANKMAN", 
    "PreviewTankman", 
    "R", 
    "TOOLTIPS", 
    "Tankman", 
    "TankmanDescr", 
    "_SIMPLE_SKILL", 
    "_SimpleSkill", 
    "absolute_import", 
    "backport", 
    "first", 
    "getBigIconPath", 
    "getCrewPreviewTitle", 
    "getCustomHeader", 
    "getCustomTitle", 
    "getPreviewCrewMemberArgs", 
    "isValidCrewForVehicle", 
    "makeString", 
    "makeTmanDescrByTmanData", 
    "namedtuple", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.CrewConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DONT_SHOW_LEVEL", 
    "MAX_BONUS_SKILLS_AMOUNT", 
    "MAX_FULL_SKILLS_FOR_DISCOUNT", 
    "MAX_MAJOR_SKILLS_AMOUNT", 
    "NEW_SKILL", 
    "NO_TANKMAN", 
    "SKILL_EFFICIENCY_MAX_LEVEL", 
    "SKILL_EFFICIENCY_UNTRAINED", 
    "SKILL_MAX_LEVEL", 
    "SKILL_MIN_LEVEL", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.CrewConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.CrewConstants"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.GIRL_EMPTY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

girl-empty

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.ItemPackType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 92, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ATTACHMENT", 
    "BADGE", 
    "BLUEPRINT", 
    "BLUEPRINT_ANY", 
    "BLUEPRINT_INTELEGENCE_DATA", 
    "BLUEPRINT_NATIONAL", 
    "BLUEPRINT_NATIONAL_ANY", 
    "BLUEPRINT_NATIONAL_RANDOM", 
    "CAMOUFLAGE_ALL", 
    "CAMOUFLAGE_DESERT", 
    "CAMOUFLAGE_SUMMER", 
    "CAMOUFLAGE_WINTER", 
    "CREW_100", 
    "CREW_50", 
    "CREW_75", 
    "CREW_BOOK", 
    "CREW_BOOK_BROCHURE", 
    "CREW_BOOK_BROCHURE_RANDOM", 
    "CREW_BOOK_CREW_BOOK", 
    "CREW_BOOK_GUIDE", 
    "CREW_BOOK_GUIDE_RANDOM", 
    "CREW_BOOK_MANUAL_RANDOM", 
    "CREW_BOOK_PERSONAL_BOOK", 
    "CREW_BOOK_RANDOM", 
    "CREW_BOOK_UNIVERSAL_BOOK", 
    "CREW_BOOK_UNIVERSAL_BROCHURE", 
    "CREW_BOOK_UNIVERSAL_GUIDE", 
    "CREW_BUNDLE", 
    "CREW_CUSTOM", 
    "CUSTOM_BATTLE_PASS_POINTS", 
    "CUSTOM_BPCOIN", 
    "CUSTOM_CREDITS", 
    "CUSTOM_CREW_100", 
    "CUSTOM_CRYSTAL", 
    "CUSTOM_EQUIP_COIN", 
    "CUSTOM_EQUIP_COIN_EXTERNAL", 
    "CUSTOM_EVENT_COIN", 
    "CUSTOM_EVENT_COIN_EXTERNAL", 
    "CUSTOM_FREE_XP", 
    "CUSTOM_GOLD", 
    "CUSTOM_PREMIUM", 
    "CUSTOM_PREMIUM_PLUS", 
    "CUSTOM_REFERRAL_CREW", 
    "CUSTOM_SEVERAL_SLOTS", 
    "CUSTOM_SLOT", 
    "CUSTOM_SUPPLY_POINT", 
    "CUSTOM_X3_CREW_BONUS", 
    "CUSTOM_X5_BATTLE_BONUS", 
    "DECAL_1", 
    "DECAL_2", 
    "DEMOUNT_KIT", 
    "DEMOUNT_KITS", 
    "FRONTLINE_TOKEN", 
    "GOODIE_CREDITS", 
    "GOODIE_CREW_EXPERIENCE", 
    "GOODIE_EXPERIENCE", 
    "GOODIE_FREE_AND_CREW_EXPERIENCE", 
    "GOODIE_FREE_EXPERIENCE", 
    "GOODIE_FRONTLINE_EXPERIENCE", 
    "GOODIE_GOLD", 
    "GOODIE_RECERTIFICATIONFORM", 
    "ITEM_CREW_SKIN", 
    "ITEM_DEVICE", 
    "ITEM_EQUIPMENT", 
    "ITEM_SHELL", 
    "MODIFICATION", 
    "OFFER", 
    "OFFER_BATTLE_BOOSTER", 
    "OFFER_BROCHURE", 
    "PAINT_ALL", 
    "PAINT_DESERT", 
    "PAINT_SUMMER", 
    "PAINT_WINTER", 
    "PERSONAL_NUMBER", 
    "PLAYER_BADGE", 
    "PROJECTION_DECAL", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "SINGLE_ACHIEVEMENTS", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN_INFO", 
    "VEHICLE", 
    "VEHICLE_AT_SPG", 
    "VEHICLE_HEAVY", 
    "VEHICLE_LIGHT", 
    "VEHICLE_MEDIUM", 
    "VEHICLE_SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.MAX_SKILL_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.NEW_SKILL_ICON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

preview_new_skill_trained

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.NO_TANKMAN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_previewData", 
    "backportSkillList", 
    "bigIconPath", 
    "extensionLessIcon", 
    "fullUserName", 
    "previewVehicleName"
  ], 
  "bases": [
    "gui.shared.gui_items.Tankman.Tankman"
  ]
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman.backportSkillList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman.bigIconPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman.extensionLessIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman.fullUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman.previewVehicleName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.R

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 136, 
  "attribute_names": [
    "NO_VEHICLE_INV_ID", 
    "ROLES", 
    "TANKMEN_ROLES_ORDER", 
    "_NON_COMMANDER_SKILLS", 
    "_Tankman__brotherhoodMarkedAsActive", 
    "_Tankman__descriptor", 
    "_Tankman__packSkill", 
    "_bonusSkills", 
    "_buildSkills", 
    "_buildSkillsMap", 
    "_combinedRoles", 
    "_comparator", 
    "_compare", 
    "_dismissedAt", 
    "_equippedSkinID", 
    "_invID", 
    "_isDismissed", 
    "_itemTypeID", 
    "_itemTypeName", 
    "_itemsCache", 
    "_nationID", 
    "_skills", 
    "_skillsMap", 
    "_skinID", 
    "_vehicleBonuses", 
    "_vehicleDescr", 
    "_vehicleInvID", 
    "_vehicleNativeDescr", 
    "_vehicleSlotIdx", 
    "allSkillsLearned", 
    "availableSkills", 
    "bigIconDynAccessorWithSkin", 
    "bonusRoles", 
    "bonusSkills", 
    "bonusSkillsCount", 
    "bonusSkillsCountByRole", 
    "bonusSkillsLevels", 
    "bonusSlotsLevels", 
    "brotherhoodIsActive", 
    "buildBonusSkills", 
    "canHaveBoosterBonus", 
    "canLearnSkills", 
    "canUseSkillsInCurrentVehicle", 
    "combinedRoles", 
    "crewLevelIncrease", 
    "currentVehicleSkillsEfficiency", 
    "descriptor", 
    "dismissedAt", 
    "earnedSkills", 
    "earnedSkillsCount", 
    "efficiencyRoleLevel", 
    "extensionLessIcon", 
    "extensionLessIconRank", 
    "firstUserName", 
    "freeSkills", 
    "freeSkillsCount", 
    "freeSkillsNames", 
    "fullUserName", 
    "getDescription", 
    "getExtensionLessIconWithSkin", 
    "getFullUserNameWithSkin", 
    "getKpi", 
    "getNextLevelXpCost", 
    "getNextSkillXpCost", 
    "getPossibleSkills", 
    "getPossibleSkillsByRole", 
    "getVehicle", 
    "hasLowEfficiencyOnCurrentVehicle", 
    "hasNewSkill", 
    "hasSkillToLearn", 
    "icon", 
    "iconRank", 
    "invID", 
    "isDismissed", 
    "isFemale", 
    "isInNativeTank", 
    "isInPremiumTank", 
    "isInSkin", 
    "isInTank", 
    "isLockedByVehicle", 
    "isMaxCurrentVehicleSkillsEfficiency", 
    "isMaxRoleEfficiency", 
    "isMaxRoleLevel", 
    "isMaxSkillEfficiency", 
    "isRestorable", 
    "isSearchableByName", 
    "isSearchableBySkinName", 
    "isUntrained", 
    "itemTypeID", 
    "itemTypeName", 
    "lastUserName", 
    "loreDescription", 
    "maxSkillsCount", 
    "nationID", 
    "nativeTankRealRoleLevel", 
    "newBonusSkillsCountByRole", 
    "newFreeSkillsCount", 
    "newSkillsCount", 
    "rankUserName", 
    "realRoleLevel", 
    "rebuildSkills", 
    "role", 
    "roleLevel", 
    "roleUserName", 
    "roles", 
    "rolesInNativeVehicle", 
    "selectedFreeSkillsCount", 
    "setBrotherhoodActivity", 
    "setCombinedRoles", 
    "skillAlreadyLearned", 
    "skillIsInProgress", 
    "skillRoles", 
    "skills", 
    "skillsCount", 
    "skillsEfficiency", 
    "skillsEfficiencyXP", 
    "skillsInProgress", 
    "skillsLevels", 
    "skillsMap", 
    "skin", 
    "skinID", 
    "updateBonusesFromVehicle", 
    "vehicleBonuses", 
    "vehicleDescr", 
    "vehicleInvID", 
    "vehicleNativeDescr", 
    "vehicleNativeType", 
    "vehicleSlotIdx"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.ROLES

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman._Tankman__packSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman._buildSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman._buildSkillsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman._equippedSkinID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.allSkillsLearned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.availableSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.bigIconDynAccessorWithSkin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.bonusRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.bonusSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.bonusSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.bonusSkillsCountByRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.bonusSkillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.bonusSlotsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.brotherhoodIsActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.buildBonusSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.canHaveBoosterBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.canLearnSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.canUseSkillsInCurrentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.combinedRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.crewLevelIncrease

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.currentVehicleSkillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.descriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.dismissedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.earnedSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.earnedSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.efficiencyRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.extensionLessIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.extensionLessIconRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.firstUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.freeSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.freeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.freeSkillsNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.fullUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getExtensionLessIconWithSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getFullUserNameWithSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getKpi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getNextLevelXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getNextSkillXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getPossibleSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getPossibleSkillsByRole

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.hasLowEfficiencyOnCurrentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.hasNewSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.hasSkillToLearn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.iconRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isDismissed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isFemale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isInNativeTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isInPremiumTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isInSkin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isInTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isLockedByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isMaxCurrentVehicleSkillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isMaxRoleEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isMaxRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isMaxSkillEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isRestorable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isSearchableByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isSearchableBySkinName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isUntrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.lastUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.loreDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.maxSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.nativeTankRealRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.newBonusSkillsCountByRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.newFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.newSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.rankUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.realRoleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.rebuildSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.roleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.roleUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.roles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.rolesInNativeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.selectedFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.setBrotherhoodActivity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.setCombinedRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, combinedRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillAlreadyLearned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillIsInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillsEfficiencyXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillsInProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillsMap

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skinID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.updateBonusesFromVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.vehicleBonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.vehicleDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.vehicleInvID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.vehicleNativeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.vehicleNativeType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.vehicleSlotIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 93, 
  "attribute_names": [
    "_TankmanDescr__findAffordableLevel", 
    "_TankmanDescr__initBonusSkillLevels", 
    "_TankmanDescr__initFromCompactDescr", 
    "_TankmanDescr__levelUpLastSkill", 
    "_TankmanDescr__paramsOnVehicle", 
    "_TankmanDescr__readSkills", 
    "_updateRank", 
    "addSkill", 
    "addXP", 
    "bonusSkills", 
    "bonusSkillsLevels", 
    "checkCrewRestrictionsByVehicleTags", 
    "checkRestrictionsByVehicleTags", 
    "checkSkillsRestrictionsByVehicleTags", 
    "dropIrrelevantSkills", 
    "dropSkill", 
    "dropSkills", 
    "earnedSkills", 
    "earnedSkillsCount", 
    "freeSkills", 
    "freeXP", 
    "getActiveBonusSkills", 
    "getActiveSkills", 
    "getActiveSkillsMask", 
    "getBattleXpGainFactor", 
    "getBonusSkillsForRole", 
    "getFullSkillsCount", 
    "getNewBonusSkillsCount", 
    "getNewSkillsCount", 
    "getPassport", 
    "getPossibleBonusSkills", 
    "getResidualXpForNextSkillLevel", 
    "getRestrictions", 
    "getRoleBonusSkills", 
    "getSkillLevelFromXp", 
    "getSkillsCountFromXp", 
    "getSkillsMask", 
    "getTotalSkillsProgress", 
    "getTotalSkillsProgressPercent", 
    "getXpCostForSkillsLevels", 
    "gid", 
    "group", 
    "hasMaxEfficiency", 
    "hasSkills", 
    "irrelevantSkills", 
    "isFreeDropSkills", 
    "isFreeSkillCompletionRequiped", 
    "isMaxSkillXp", 
    "isMaxedXp", 
    "isOwnVehicleOrPremium", 
    "isRestorable", 
    "isUnique", 
    "kpi", 
    "lastSkillLevel", 
    "lastSkillNumber", 
    "lastSkillSeqNumber", 
    "levelUpXpCost", 
    "makeCompactDescr", 
    "maxSkillsCount", 
    "nativeRoles", 
    "needEfficiencyXP", 
    "needXpForMaxSkills", 
    "needXpForVeteran", 
    "newFreeSkillsCount", 
    "replaceFreeSkill", 
    "replacePassport", 
    "respecialize", 
    "roleID", 
    "roleLevel", 
    "selectedBonusSkillsCount", 
    "selectedFreeSkills", 
    "selectedFreeSkillsCount", 
    "selectedSkills", 
    "selectedSkillsCount", 
    "skillLevel", 
    "skillLevels", 
    "skillUpXpCost", 
    "skills", 
    "skillsEfficiency", 
    "totalBonusSkills", 
    "totalMajorSkills", 
    "totalXP", 
    "truncateXP", 
    "validatePassport", 
    "validateSkill", 
    "validateSkillEquipment", 
    "validateSkillUtilization", 
    "vehicleTypeCompDescr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr._TankmanDescr__findAffordableLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentLevel, skillNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr._TankmanDescr__initBonusSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr._TankmanDescr__initFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, battleOnly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr._TankmanDescr__levelUpLastSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr._TankmanDescr__paramsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr._TankmanDescr__readSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cd, numSkills)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr._updateRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.addSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.addXP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.bonusSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.bonusSkillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.checkCrewRestrictionsByVehicleTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.checkRestrictionsByVehicleTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, restrictionType, errorMessage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.checkSkillsRestrictionsByVehicleTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.dropIrrelevantSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.dropSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.dropSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.earnedSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.earnedSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.freeSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.freeXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getActiveBonusSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getActiveSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getActiveSkillsMask

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getBattleXpGainFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType, commanderTutorXpBonusFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getBonusSkillsForRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getFullSkillsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getNewBonusSkillsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getNewSkillsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getPassport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getPossibleBonusSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getResidualXpForNextSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getRoleBonusSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, activeRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getSkillLevelFromXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (skillsNum, availableXp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getSkillsCountFromXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (availableXp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getSkillsMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getTotalSkillsProgress

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getTotalSkillsProgressPercent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getXpCostForSkillsLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (lastSkillLevel, lastSkillSeqNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.gid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.group

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.hasMaxEfficiency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.hasSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.irrelevantSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.isFreeDropSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.isFreeSkillCompletionRequiped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, curUtilization)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.isMaxSkillXp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.isMaxedXp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.isOwnVehicleOrPremium

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.isRestorable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.kpi

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.lastSkillLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.lastSkillNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.lastSkillSeqNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.levelUpXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (fromSkillLevel, skillSeqNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.makeCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.maxSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.nativeRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.needEfficiencyXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.needXpForMaxSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.needXpForVeteran

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.newFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.replaceFreeSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldSkillName, newSkillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.replacePassport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.respecialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newVehicleTypeID, newSkillsEfficiency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.roleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.roleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.selectedBonusSkillsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.selectedFreeSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.selectedFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.selectedSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.selectedSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.skillLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.skillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, activeRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.skillUpXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (lastSkillSeqNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.skills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.skillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.totalBonusSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.totalMajorSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.totalXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.truncateXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.validatePassport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, isFemale, fnGroupID, firstNameID, lnGroupID, lastNameID, iGroupID, iconID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.validateSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.validateSkillEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr, idxInCrew, equipment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.validateSkillUtilization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.vehicleTypeCompDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SIMPLE_SKILL

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "crewCustomName", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "extensionLessIconName", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_SimpleSkill(name, crewCustomName, userName, extensionLessIconName)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "crewCustomName", 
    "extensionLessIconName", 
    "name", 
    "userName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _SimpleSkill object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _SimpleSkill object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill.crewCustomName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill.extensionLessIconName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill.userName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.getBigIconPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, iconID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.getCrewPreviewTitle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (title, itemCrew)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.getCustomHeader

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (customCrew)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.getCustomTitle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skill, role, forOne)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.getPreviewCrewMemberArgs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (isCustom, slotIdx, tankman)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.isValidCrewForVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankmenItems, roles)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.makeString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.makeTmanDescrByTmanData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tmanData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.isRestorable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.lastSkillNumber (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.roleID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.skillUpXpCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getActiveSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.skillLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.isUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.hasMaxEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.replaceFreeSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.nativeRoles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.addSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.replacePassport (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getTotalSkillsProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getFullSkillsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.irrelevantSkills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr._TankmanDescr__initFromCompactDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.dropIrrelevantSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.group (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.needXpForMaxSkills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getPossibleBonusSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.validateSkillUtilization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.addXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getRestrictions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.lastSkillLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getRoleBonusSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getXpCostForSkillsLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.isMaxSkillXp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.freeXP (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getBattleXpGainFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.needEfficiencyXP (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.totalXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr._TankmanDescr__initBonusSkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr._TankmanDescr__levelUpLastSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getBonusSkillsForRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.maxSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.freeSkills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.selectedSkills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.validatePassport (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.earnedSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.dropSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.isFreeSkillCompletionRequiped (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.skills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr._updateRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getSkillLevelFromXp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.checkSkillsRestrictionsByVehicleTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.kpi (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.isOwnVehicleOrPremium (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.roleLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getResidualXpForNextSkillLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.selectedSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.needXpForVeteran (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.vehicleTypeCompDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.validateSkillEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.hasSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.isFreeDropSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.checkRestrictionsByVehicleTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.bonusSkillsLevels (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getTotalSkillsProgressPercent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getActiveSkillsMask (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.skillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getSkillsMask (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getSkillsCountFromXp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.totalMajorSkills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getActiveBonusSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.newFreeSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.selectedFreeSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.dropSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.selectedBonusSkillsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.truncateXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.isMaxedXp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getNewBonusSkillsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.selectedFreeSkills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr._TankmanDescr__findAffordableLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.levelUpXpCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.bonusSkills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.skillsEfficiency (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.respecialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.validateSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr._TankmanDescr__readSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.totalBonusSkills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.checkCrewRestrictionsByVehicleTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.lastSkillSeqNumber (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.gid (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.makeCompactDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getPassport (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.earnedSkills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr.getNewSkillsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.TankmanDescr._TankmanDescr__paramsOnVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman - **INHERITS** -> gui.shared.gui_items.Tankman.Tankman (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman.previewVehicleName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman.backportSkillList (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman.extensionLessIcon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman.bigIconPath (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.PreviewTankman.fullUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isRestorable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isInNativeTank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.extensionLessIconRank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.hasNewSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.maxSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.combinedRoles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.vehicleDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.iconRank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.firstUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.bonusSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.loreDescription (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isInSkin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isLockedByVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.role (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.nationID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.allSkillsLearned (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.itemTypeID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skinID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isSearchableBySkinName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.freeSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.lastUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.extensionLessIcon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.freeSkills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillsEfficiency (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.earnedSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isUntrained (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.roles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.vehicleSlotIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillRoles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isMaxRoleLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.vehicleNativeType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillsInProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman._equippedSkinID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.invID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.roleLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.buildBonusSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.itemTypeName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getNextLevelXpCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isSearchableByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.ROLES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.freeSkillsNames (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.availableSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.rankUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.vehicleNativeDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillsLevels (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.setCombinedRoles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isInTank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillIsInProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.dismissedAt (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillAlreadyLearned (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.descriptor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getNextSkillXpCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.canLearnSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.newSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.newFreeSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getKpi (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isDismissed (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman._buildSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman._Tankman__packSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.brotherhoodIsActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.bonusRoles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.vehicleBonuses (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.crewLevelIncrease (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.vehicleInvID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.bonusSlotsLevels (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman._buildSkillsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.hasSkillToLearn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.rebuildSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.realRoleLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.roleUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isInPremiumTank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.icon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getPossibleSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.bonusSkills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.skillsMap (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.bonusSkillsLevels (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.isFemale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.fullUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.Tankman.earnedSkills (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.ItemPackType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.CrewConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.CrewConstants - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper.CrewConstants._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill.crewCustomName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill.name (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.crew_tab_helper._SimpleSkill.extensionLessIconName (Runtime property descriptor)