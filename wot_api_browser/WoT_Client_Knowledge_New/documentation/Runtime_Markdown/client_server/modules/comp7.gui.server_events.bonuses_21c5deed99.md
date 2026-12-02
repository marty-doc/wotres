# comp7.gui.server_events.bonuses

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/comp7.gui.server_events.bonuses
- **Objects:** 58
- **Updated:** 2026-12-02 10:58:27

## Objects

### comp7.gui.server_events.bonuses

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/server_events/bonuses.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "COMP7_TOKEN_WEEKLY_REWARD_NAME", 
    "COMP7_WEEKLY_QUESTS_COMPLETE_TOKEN_REGEXP", 
    "Comp7TokenWeeklyRewardBonus", 
    "TOOLTIPS", 
    "TokensBonus", 
    "_logger", 
    "absolute_import", 
    "isComp7WeeklyQuestToken", 
    "logging", 
    "makeTooltip"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.COMP7_TOKEN_WEEKLY_REWARD_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp7TokenWeeklyReward

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7.gui.server_events.bonuses.Comp7TokenWeeklyRewardBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getTooltip", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7.gui.server_events.bonuses.Comp7TokenWeeklyRewardBonus.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.Comp7TokenWeeklyRewardBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7.gui.server_events.bonuses.Comp7TokenWeeklyRewardBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.Comp7TokenWeeklyRewardBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### comp7.gui.server_events.bonuses.TOOLTIPS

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### comp7.gui.server_events.bonuses.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### comp7.gui.server_events.bonuses.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### comp7.gui.server_events.bonuses.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### comp7.gui.server_events.bonuses.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### comp7.gui.server_events.bonuses.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### comp7.gui.server_events.bonuses.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### comp7.gui.server_events.bonuses.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TOOLTIPS"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.server_events.bonuses.TokensBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "TOKENS", 
    "_TOKEN_RECORD", 
    "formatValue", 
    "getCount", 
    "getTokens", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TokensBonus._TOKEN_RECORD

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

_TOKEN_RECORD(id, expires, count, limit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TokensBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TokensBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TokensBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TokensBonus.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TokensBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TokensBonus.getTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TokensBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses.TokensBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.server_events.bonuses.TokensBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.server_events.bonuses._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### comp7.gui.server_events.bonuses.isComp7WeeklyQuestToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.server_events.bonuses.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- comp7.gui.server_events.bonuses.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.roleForSkill (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.getAwardBody (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.level (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.crewRole (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TOOLTIPS - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TOOLTIPS.template_all_short (Runtime class dictionary)
- comp7.gui.server_events.bonuses - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7.gui.server_events.bonuses - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.server_events.bonuses.TokensBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- comp7.gui.server_events.bonuses.TokensBonus - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TokensBonus.getTokens (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TokensBonus - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TokensBonus.getCount (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TokensBonus - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TokensBonus.formatValue (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TokensBonus - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TokensBonus.isShowInGUI (Runtime class dictionary)
- comp7.gui.server_events.bonuses.TokensBonus - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.TokensBonus._TOKEN_RECORD (Runtime class dictionary)
- comp7.gui.server_events.bonuses.Comp7TokenWeeklyRewardBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- comp7.gui.server_events.bonuses.Comp7TokenWeeklyRewardBonus - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.Comp7TokenWeeklyRewardBonus.getTooltip (Runtime class dictionary)
- comp7.gui.server_events.bonuses.Comp7TokenWeeklyRewardBonus - **DECLARES_METHOD** -> comp7.gui.server_events.bonuses.Comp7TokenWeeklyRewardBonus.isShowInGUI (Runtime class dictionary)