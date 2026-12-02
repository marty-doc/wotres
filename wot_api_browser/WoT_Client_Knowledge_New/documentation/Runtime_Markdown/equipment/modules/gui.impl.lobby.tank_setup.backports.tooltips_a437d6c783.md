# gui.impl.lobby.tank_setup.backports.tooltips

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.backports.tooltips
- **Objects:** 350
- **Updated:** 2026-12-02 11:13:25

## Objects

### gui.impl.lobby.tank_setup.backports.tooltips

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BattleAbilitiesToolitpBuilder", 
    "BattleBoostersTooltipBuilder", 
    "ConsumableToolitpBuilder", 
    "HangarModuleTooltipBuilder", 
    "IItemsCache", 
    "ILoadoutController", 
    "OptDeviceTooltipBuilder", 
    "PANEL_SLOT_TOOLTIPS", 
    "ShellTooltipBuilder", 
    "TOOLTIPS", 
    "TOOLTIPS_CONSTANTS", 
    "TankSetupConstants", 
    "TankSetupFields", 
    "VehModuleTooltipBuilder", 
    "Vehicle", 
    "_PanelSlotTooltip", 
    "createTooltipData", 
    "dependency", 
    "getShellsPriceDiscountTooltipData", 
    "getSlotSpecTooltipData", 
    "getSlotTooltipData", 
    "namedtuple"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getSlotItem", 
    "getEmptyTooltip", 
    "getInSlotTooltipData", 
    "getSpecialInfoSlotTooltip", 
    "getTooltipData", 
    "getVehicle", 
    "itemsCache"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder._getSlotItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder.getEmptyTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder.getSpecialInfoSlotTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, slotID, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _, slotID, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ConsumableToolitpBuilder__loadoutController", 
    "_getSlotItem", 
    "getEmptyTooltip", 
    "getVehicle"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder._getSlotItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder.getEmptyTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder.getVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache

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

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS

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

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles, Hangar and Garage

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS_CONSTANTS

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

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TankSetupConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "APPLY_DEFAULT", 
    "APPLY_TYPE", 
    "APPLY_VEHICLE", 
    "BATTLE_ABILITIES", 
    "BATTLE_BOOSTERS", 
    "CONSUMABLES", 
    "CREW_BOOSTERS", 
    "EMPTY", 
    "EQUIP_COIN_INFO_TOOLTIP", 
    "OPT_DEVICES", 
    "SHELLS", 
    "SPECIAL_SETUP_INFO_SLOT_TOOLTIP", 
    "TAB_MODERNIZED", 
    "TAB_SIMPLE", 
    "TOGGLE_CAMOUFLAGE", 
    "TOGGLE_SHELLS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TankSetupConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TankSetupConstants"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TankSetupFields

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AMMO_PANEL_SLOT", 
    "TANK_SETUP_CARD", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.TankSetupFields._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TankSetupFields"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 351, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** User Interface, Vehicles, Entities and Components

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** User Interface, Vehicles, Entities and Components

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__getStateLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Store and Purchases

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.activeInNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.calcCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Vehicle Physics and Movement

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Damage and Destruction, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Clans and Team Play, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Progression and Economy

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Vehicle Customization, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Statistics and Analytics, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Statistics and Analytics, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getCrewBySkillLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Localization and Text

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** User Interface, Vehicles, Entities and Components

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, File System and Packages, User Interface, Resources and Configuration

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getRentPackageActionPrc

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, File System and Packages, User Interface, Resources and Configuration

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, File System and Packages, User Interface, Resources and Configuration

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Store and Purchases

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Turrets and Guns

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface, Turrets and Guns

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Vehicle Customization, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Store and Purchases

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, File System and Packages, User Interface, Resources and Configuration

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Store and Purchases

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Ballistics and Shells, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Vehicle Customization, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Turrets and Guns

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Damage and Destruction, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.installPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Progression and Economy

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Progression and Economy

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Vehicle Customization, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isDisabledInPremIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isDisabledInRoaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Events and Handlers, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isModeHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Client-Server Communication, Events and Handlers, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, Clans and Team Play, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOnlyForComp7Battles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOnlyForEventBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, Battle Modes and Scenarios, Events and Handlers

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Progression and Economy

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Progression and Economy

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Store and Purchases

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Store and Purchases

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Vehicle Customization, User Interface, Progression and Economy

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Store and Purchases

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Store and Purchases

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Animation, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Store and Purchases

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Store and Purchases

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRoleSlotActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRotationApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Vehicle Physics and Movement

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Matchmaker and Matchmaking

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Store and Purchases

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Store and Purchases

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Store and Purchases

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.modelState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Progression and Economy

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Progression and Economy

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentExpiryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, File System and Packages, User Interface, Resources and Configuration

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Store and Purchases

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Ballistics and Shells, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Turrets and Guns

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface, Resources and Configuration

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.backports.tooltips.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.level (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TankSetupFields - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips.TankSetupFields - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TankSetupFields._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips.TankSetupConstants - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder - **INHERITS** -> gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder._getSlotItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder.getVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder.getEmptyTooltip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.typeDescr (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasTurrets (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.roleLabel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.radio (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.lastCrew (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._getShortInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isGroupReady (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.roleActions (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.consumables (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.settings (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.gun (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.initCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getAnchors (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.clanLock (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.optDevices (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.postProgression (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.tags (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._buildCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.searchableUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isSelected (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.mayRent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.miscAttrs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.setOutfits (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isEvent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isPurchased (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.chassis (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.bonuses (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._compare (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.buyPrices (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.canSell (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isWotPlus (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.turret (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isInBattle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.lock (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isCollectible (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.type (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.engine (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isInUnit (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.iconContour (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.battleBoosters (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.repairCost (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.setupLayouts (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getMechanics (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.discountPercentage (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasConsumables (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isScout (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.restorePrice (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.longUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isXPToTman (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.setCustomState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasStyle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.typeUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.clearCustomState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.mayPurchase (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasOutfit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isFavorite (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.iconSmall (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasLockMode (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isObserver (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.unlockedBy (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.canTradeIn (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isExternalRent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isBroken (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.crew (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRented (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isSecret (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentCompensation (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.name (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.level (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.canTradeOff (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getRentPackage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isPremium (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.groupIDs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isTelecom (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isUnique (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.health (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.invID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRentable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasShells (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._getDescriptor (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isFullyElite (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.modules (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.outfits (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.iconUnique (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.minRentDuration (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getShopIcon (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.xp (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.shells (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isDisabled (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.mayRestore (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isCrewFull (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._mayPurchase (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAlive (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.compactDescr (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.battleAbilities (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isElite (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isSpecial (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.fuelTank (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.fullDescription (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentPackages (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.copyCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.crewIndices (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._sortByType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasCrew (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getCustomState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.modelState (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.role (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isModeHidden (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.minRentPrice (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.icon (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.userName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getOutfit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.installPostProgression (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.shortUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder - **INHERITS** -> gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder._getSlotItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder.getEmptyTooltip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder.getSpecialInfoSlotTooltip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder.getInSlotTooltipData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder.getVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder - **INHERITS** -> gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder._getSlotItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder.getEmptyTooltip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder._getInSlotTooltipAlias (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder._getTooltipSpecialAlias (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder.getVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder - **INHERITS** -> gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder._getSlotItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder.getVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder._getInSlotTooltipAlias (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder.getEmptyTooltip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder - **INHERITS** -> gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder._getSlotItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder.getVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder._getInSlotTooltipAlias (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder._getTooltipSpecialAlias (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder._getSlotItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder.getPanelSlotTooltip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder.getEmptyTooltip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder._getInSlotTooltipAlias (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder.getSpecialInfoSlotTooltip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder.getInSlotTooltipData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder._getTooltipSpecialAlias (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder.getVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.ILoadoutController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips.ILoadoutController - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips.ILoadoutController.interactor (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.ILoadoutController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.ILoadoutController.setInteractor (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.ILoadoutController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips.ILoadoutController.clearInteractor (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.VehModuleTooltipBuilder - **INHERITS** -> gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip._make (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip.tooltip (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip._replace (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip._asdict (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip.emptyTooltip (Runtime property descriptor)