# gui.shared.gui_items.artefacts

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.artefacts
- **Objects:** 350
- **Updated:** 2026-12-02 11:16:33

## Objects

### gui.shared.gui_items.artefacts

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/artefacts.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 61, 
  "attribute_names": [
    "ARTEFACTS", 
    "BattleAbility", 
    "BattleBooster", 
    "Currency", 
    "Equipment", 
    "FittingItem", 
    "GUI_ITEM_ECONOMY_CODE", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "IEpicBattleMetaGameController", 
    "ILobbyContext", 
    "ITEM_OPERATION", 
    "ITEM_PRICE_EMPTY", 
    "ITEM_TYPES", 
    "ItemPrice", 
    "KPI", 
    "LOG_CURRENT_EXCEPTION", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "MONEY_UNDEFINED", 
    "Money", 
    "OptionalDevice", 
    "R", 
    "RES_ICONS", 
    "RemovableDevice", 
    "SLOT_HIGHLIGHT_TYPES", 
    "STORE_CONSTANTS", 
    "SoftException", 
    "TAG_BUILTIN_PERK_BOOSTER", 
    "TAG_CREW_BATTLE_BOOSTER", 
    "TAG_EQUEPMENT_BUILTIN", 
    "TAG_NOT_FOR_SALE", 
    "TAG_OPT_DEVICE_DELUXE", 
    "TAG_OPT_DEVICE_HIDE_IF_NOT_IN_SHOP", 
    "TAG_OPT_DEVICE_TROPHY_BASIC", 
    "TAG_OPT_DEVICE_TROPHY_UPGRADED", 
    "TAG_TRIGGER", 
    "TOKEN_CREW_PERK_BOOST", 
    "TOKEN_CREW_PERK_REPLACE", 
    "TOKEN_OPT_DEVICE_DELUXE", 
    "TOKEN_OPT_DEVICE_SIMPLE", 
    "VehicleArtefact", 
    "absolute_import", 
    "artefacts", 
    "backport", 
    "collectKpi", 
    "dependency", 
    "getKpiFormatDescription", 
    "getSkillUserName", 
    "i18n", 
    "isSkillLearnt", 
    "replaceHyphenToUnderscore", 
    "stripColorTagDescrTags", 
    "tankmen", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.ARTEFACTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 903, 
  "attribute_names": [
    "ACTIONSTUB_NAME", 
    "ADAPTATIONHEALTHRESTORE_BATTLEDESCR", 
    "ADAPTATIONHEALTHRESTORE_DESCR", 
    "ADAPTATIONHEALTHRESTORE_LONGDESCR", 
    "ADAPTATIONHEALTHRESTORE_NAME", 
    "ADAPTATIONHEALTHRESTORE_SHORTDESCR", 
    "ADDITINVISIBILITYDEVICEBATTLEBOOSTER_DESCR", 
    "ADDITINVISIBILITYDEVICEBATTLEBOOSTER_GAIN_DELUXE", 
    "ADDITINVISIBILITYDEVICEBATTLEBOOSTER_GAIN_SIMPLE", 
    "ADDITINVISIBILITYDEVICEBATTLEBOOSTER_LONG_SPECIAL", 
    "ADDITINVISIBILITYDEVICEBATTLEBOOSTER_NAME", 
    "ADDITINVISIBILITYDEVICEBATTLEBOOSTER_SHORT_SPECIAL", 
    "ADDITIONALINVISIBILITYDEVICE_LONG_SPECIAL", 
    "ADDITIONALINVISIBILITYDEVICE_NAME", 
    "ADDITIONALINVISIBILITYDEVICE_SHORT_SPECIAL", 
    "ADDITIONALINVISIBILITYDEVICE_TIER1_NAME", 
    "ADDITIONALINVISIBILITYDEVICE_TIER2_NAME", 
    "ADDITIONALINVISIBILITYDEVICE_TIER3_NAME", 
    "ADDITIONAL_ARMOR_PLATES_1_NAME", 
    "ADDITIONAL_ARMOR_PLATES_2_NAME", 
    "AFTERBURNING_DESCR", 
    "AFTERBURNING_NAME", 
    "AIMINGSTABILIZERBATTLEBOOSTER_DESCR", 
    "AIMINGSTABILIZERBATTLEBOOSTER_GAIN_DELUXE", 
    "AIMINGSTABILIZERBATTLEBOOSTER_GAIN_SIMPLE", 
    "AIMINGSTABILIZERBATTLEBOOSTER_LONG_SPECIAL", 
    "AIMINGSTABILIZERBATTLEBOOSTER_NAME", 
    "AIMINGSTABILIZERBATTLEBOOSTER_SHORT_SPECIAL", 
    "AIMINGSTABILIZER_LONG_SPECIAL", 
    "AIMINGSTABILIZER_MK1_NAME", 
    "AIMINGSTABILIZER_MK2_NAME", 
    "AIMINGSTABILIZER_NAME", 
    "AIMINGSTABILIZER_TIER1_NAME", 
    "AIMINGSTABILIZER_TIER2_NAME", 
    "ALL_ACTION_ENUM", 
    "ALL_DESCRIPTION_ENUM", 
    "ALL_GAIN_ENUM", 
    "ANTIFRAGMENTATIONLINING_LONG_SPECIAL", 
    "ANTIFRAGMENTATIONLINING_NAME", 
    "ANTIFRAGMENTATIONLINING_SHORT_SPECIAL", 
    "ANTIFRAGMENTATIONLINING_TIER1_NAME", 
    "ANTIFRAGMENTATIONLINING_TIER2_NAME", 
    "ANTIFRAGMENTATIONLINING_TIER3_NAME", 
    "ANTIFRAGMENTATIONLINING_TIER4_NAME", 
    "ARCHETYPE_ADDITIONALINVISIBILITYDEVICE_NAME", 
    "ARCHETYPE_AIMINGSTABILIZER_NAME", 
    "ARCHETYPE_ANTIFRAGMENTATIONLINING_NAME", 
    "ARCHETYPE_CAMOUFLAGENET_NAME", 
    "ARCHETYPE_COATEDOPTICS_NAME", 
    "ARCHETYPE_COMMANDERSVIEW_NAME", 
    "ARCHETYPE_ENHANCEDAIMDRIVES_NAME", 
    "ARCHETYPE_EXTRAHEALTHRESERVE_NAME", 
    "ARCHETYPE_GROUSERS_NAME", 
    "ARCHETYPE_IMPROVEDCONFIGURATION_NAME", 
    "ARCHETYPE_IMPROVEDRADIOCOMMUNICATION_NAME", 
    "ARCHETYPE_IMPROVEDROTATIONMECHANISM_NAME", 
    "ARCHETYPE_IMPROVEDSIGHTS_NAME", 
    "ARCHETYPE_IMPROVEDVENTILATION_NAME", 
    "ARCHETYPE_MODERNIZEDAIMDRIVESAIMINGSTABILIZER_NAME_NOTEMPLATE", 
    "ARCHETYPE_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING_NAME_NOTEMPLATE", 
    "ARCHETYPE_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES_NAME_NOTEMPLATE", 
    "ARCHETYPE_MODERNIZEDTURBOCHARGERROTATIONMECHANISM_NAME_NOTEMPLATE", 
    "ARCHETYPE_STEREOSCOPE_NAME", 
    "ARCHETYPE_TANKRAMMER_NAME", 
    "ARCHETYPE_TEMPLATE", 
    "ARCHETYPE_TURBOCHARGER_NAME", 
    "ARTILLERY_LONGDESCR", 
    "ARTILLERY_NAME", 
    "ARTILLERY_SHORTDESCR", 
    "AUTOEXTINGUISHERS_ALWAYS", 
    "AUTOEXTINGUISHERS_DESCR", 
    "AUTOEXTINGUISHERS_LONG_SPECIAL", 
    "AUTOEXTINGUISHERS_NAME", 
    "AUTOEXTINGUISHERS_ONUSE", 
    "AUTOEXTINGUISHERS_RESTRICTION", 
    "AUTOEXTINGUISHERS_SHORT_SPECIAL", 
    "BERSERKER_BATTLEDESCR", 
    "BERSERKER_DESCR", 
    "BERSERKER_LONGDESCR", 
    "BERSERKER_NAME", 
    "BERSERKER_SHORTDESCR", 
    "BLACKOUT_HEADLIGHTS_1_NAME", 
    "BOMBER_LONGDESCR", 
    "BOMBER_NAME", 
    "BOMBER_SHORTDESCR", 
    "BRREGENERATIONKIT_BATTLEDESCR", 
    "BRREGENERATIONKIT_DESCR", 
    "BRREGENERATIONKIT_LONG_SPECIAL", 
    "BRREGENERATIONKIT_NAME", 
    "BRREGENERATIONKIT_SHORT_SPECIAL", 
    "BRREPAIRKIT_DESCR", 
    "BRREPAIRKIT_LONG_SPECIAL", 
    "BRREPAIRKIT_NAME", 
    "BRREPAIRKIT_SHORT_SPECIAL", 
    "BR_BOMBER_BATTLEDESCR", 
    "BR_BOMBER_DESCR", 
    "BR_BOMBER_LONGDESCR", 
    "BR_BOMBER_NAME", 
    "BR_BOMBER_SHORTDESCR", 
    "BR_MINEFIELD_BATTLEDESCR", 
    "BR_MINEFIELD_DESCR", 
    "BR_MINEFIELD_LONGDESCR", 
    "BR_MINEFIELD_NAME", 
    "BR_MINEFIELD_SHORTDESCR", 
    "BR_RESPAWN_NAME", 
    "BR_RESPAWN_PLATOON_DESCR", 
    "BR_RESPAWN_SOLO_DESCR", 
    "BR_SMOKE_BATTLEDESCR", 
    "BR_SMOKE_DESCR", 
    "BR_SMOKE_LONGDESCR", 
    "BR_SMOKE_NAME", 
    "BR_SMOKE_SHORTDESCR", 
    "BR_SMOKE_WITH_DAMAGE_BATTLEDESCR", 
    "BR_SMOKE_WITH_DAMAGE_DESCR", 
    "BR_SMOKE_WITH_DAMAGE_LONGDESCR", 
    "BR_SMOKE_WITH_DAMAGE_NAME", 
    "BR_SMOKE_WITH_DAMAGE_SHORTDESCR", 
    "BUILTINREPAIRKIT_ALWAYS", 
    "BUILTINREPAIRKIT_LONG_SPECIAL", 
    "BUILTINREPAIRKIT_NAME", 
    "BUILTINREPAIRKIT_ONUSE", 
    "BUILTINREPAIRKIT_RESTRICTION", 
    "CAMOUFLAGEBATTLEBOOSTER_ACTION_BOOST", 
    "CAMOUFLAGEBATTLEBOOSTER_ACTION_PERK", 
    "CAMOUFLAGEBATTLEBOOSTER_LONG_SPECIAL", 
    "CAMOUFLAGEBATTLEBOOSTER_NAME", 
    "CAMOUFLAGEBATTLEBOOSTER_SHORT_SPECIAL", 
    "CAMOUFLAGENET_BATTLEDESCR", 
    "CAMOUFLAGENET_LONG_SPECIAL", 
    "CAMOUFLAGENET_NAME", 
    "CAMOUFLAGENET_SHORT_SPECIAL", 
    "CAMOUFLAGENET_TIER2_NAME", 
    "CAMOUFLAGENET_TIER3_NAME", 
    "CHOCOLATE_ALWAYS", 
    "CHOCOLATE_DESCR", 
    "CHOCOLATE_LONG_SPECIAL", 
    "CHOCOLATE_NAME", 
    "CHOCOLATE_ONUSE", 
    "CHOCOLATE_RESTRICTION", 
    "CHOCOLATE_SHORT_SPECIAL", 
    "CLINGBRANDER_BATTLEDESCR", 
    "CLINGBRANDER_DESCR", 
    "CLINGBRANDER_LONGDESCR", 
    "CLINGBRANDER_NAME", 
    "CLINGBRANDER_SHORTDESCR", 
    "CLUTCHES_REPLACE_1_NAME", 
    "CLUTCHES_REPLACE_2_NAME", 
    "COATEDOPTICSBATTLEBOOSTER_DESCR", 
    "COATEDOPTICSBATTLEBOOSTER_GAIN_DELUXE", 
    "COATEDOPTICSBATTLEBOOSTER_GAIN_SIMPLE", 
    "COATEDOPTICSBATTLEBOOSTER_LONG_SPECIAL", 
    "COATEDOPTICSBATTLEBOOSTER_NAME", 
    "COATEDOPTICSBATTLEBOOSTER_SHORT_SPECIAL", 
    "COATEDOPTICS_LONG_SPECIAL", 
    "COATEDOPTICS_NAME", 
    "COATEDOPTICS_TIER1_NAME", 
    "COATEDOPTICS_TIER2_NAME", 
    "COATEDOPTICS_TIER3_NAME", 
    "COCACOLA_ALWAYS", 
    "COCACOLA_DESCR", 
    "COCACOLA_LONG_SPECIAL", 
    "COCACOLA_NAME", 
    "COCACOLA_ONUSE", 
    "COCACOLA_RESTRICTION", 
    "COCACOLA_SHORT_SPECIAL", 
    "COMMANDERSVIEW_LONG_SPECIAL", 
    "COMMANDERSVIEW_NAME", 
    "COMMANDERSVIEW_SHORT_SPECIAL", 
    "CORRODINGSHOT_BATTLEDESCR", 
    "CORRODINGSHOT_DESCR", 
    "CORRODINGSHOT_LONGDESCR", 
    "CORRODINGSHOT_NAME", 
    "CORRODINGSHOT_SHORTDESCR", 
    "CREWBATTLEBOOSTER_DESCR_BOOST", 
    "CREWBATTLEBOOSTER_DESCR_COMMANDER_SPECIAL", 
    "CREWBATTLEBOOSTER_DESCR_COMMON", 
    "CREWBATTLEBOOSTER_DESCR_PERK", 
    "CREWBATTLEBOOSTER_DESCR_REPLACE", 
    "CREWBATTLEBOOSTER_DESCR_SKILL", 
    "DELUXAIMINGSTABILIZER_LONG_SPECIAL", 
    "DELUXAIMINGSTABILIZER_NAME", 
    "DELUXCOATEDOPTICS_LONG_SPECIAL", 
    "DELUXCOATEDOPTICS_NAME", 
    "DELUXEADDITIONALINVISIBILITYDEVICE_LONG_SPECIAL", 
    "DELUXEADDITIONALINVISIBILITYDEVICE_NAME", 
    "DELUXEADDITIONALINVISIBILITYDEVICE_SHORT_SPECIAL", 
    "DELUXECAMOUFLAGENET_BATTLEDESCR", 
    "DELUXECAMOUFLAGENET_LONG_SPECIAL", 
    "DELUXECAMOUFLAGENET_NAME", 
    "DELUXECAMOUFLAGENET_SHORT_SPECIAL", 
    "DELUXEEXTRAHEALTHRESERVE_ADDITIONAL_DESCR", 
    "DELUXEEXTRAHEALTHRESERVE_EFFECT_CHASSISRESTORATION", 
    "DELUXEEXTRAHEALTHRESERVE_LONG_SPECIAL", 
    "DELUXEEXTRAHEALTHRESERVE_NAME", 
    "DELUXEEXTRAHEALTHRESERVE_SHORT_SPECIAL", 
    "DELUXEIMPROVEDROTATIONMECHANISM_LONG_SPECIAL", 
    "DELUXEIMPROVEDROTATIONMECHANISM_NAME", 
    "DELUXEIMPROVEDROTATIONMECHANISM_SHORT_SPECIAL", 
    "DELUXEIMPROVEDSIGHTS_LONG_SPECIAL", 
    "DELUXEIMPROVEDSIGHTS_NAME", 
    "DELUXEIMPROVEDSIGHTS_SHORT_SPECIAL", 
    "DELUXENHANCEDAIMDRIVES_LONG_SPECIAL", 
    "DELUXENHANCEDAIMDRIVES_NAME", 
    "DELUXESTEREOSCOPE_BATTLEDESCR", 
    "DELUXESTEREOSCOPE_LONG_SPECIAL", 
    "DELUXESTEREOSCOPE_NAME", 
    "DELUXESTEREOSCOPE_SHORT_SPECIAL", 
    "DELUXETURBOCHARGER_LONG_SPECIAL", 
    "DELUXETURBOCHARGER_NAME", 
    "DELUXETURBOCHARGER_SHORT_SPECIAL", 
    "DELUXIMPROVEDCONFIGURATION_LONG_SPECIAL", 
    "DELUXIMPROVEDCONFIGURATION_NAME", 
    "DELUXIMPROVEDCONFIGURATION_SHORT_SPECIAL", 
    "DELUXIMPROVEDVENTILATION_LONG_SPECIAL", 
    "DELUXIMPROVEDVENTILATION_NAME", 
    "DELUXRAMMER_LONG_SPECIAL", 
    "DELUXRAMMER_NAME", 
    "EB_MINEFIELD_DESCR", 
    "EB_MINEFIELD_LONG_DESCR", 
    "EB_MINEFIELD_NAME", 
    "EB_MINEFIELD_SHORT_DESCR", 
    "EB_REGENERATIONKIT_DESCR", 
    "EB_REGENERATIONKIT_LONG_DESCR", 
    "EB_REGENERATIONKIT_NAME", 
    "EB_REGENERATIONKIT_SHORT_DESCR", 
    "EMPTY", 
    "EMPTY_SLOT_DESCR", 
    "EMPTY_SLOT_NAME", 
    "EMPTY_SLOT_SHORT_DESCR", 
    "ENEMYSHOTPREDICTORBATTLEBOOSTER_ACTION_BOOST", 
    "ENEMYSHOTPREDICTORBATTLEBOOSTER_ACTION_PERK", 
    "ENEMYSHOTPREDICTORBATTLEBOOSTER_LONG_SPECIAL", 
    "ENEMYSHOTPREDICTORBATTLEBOOSTER_NAME", 
    "ENEMYSHOTPREDICTORBATTLEBOOSTER_SHORT_SPECIAL", 
    "ENHANCEDAIMDRIVESBATTLEBOOSTER_DESCR", 
    "ENHANCEDAIMDRIVESBATTLEBOOSTER_GAIN_DELUXE", 
    "ENHANCEDAIMDRIVESBATTLEBOOSTER_GAIN_SIMPLE", 
    "ENHANCEDAIMDRIVESBATTLEBOOSTER_LONG_SPECIAL", 
    "ENHANCEDAIMDRIVESBATTLEBOOSTER_NAME", 
    "ENHANCEDAIMDRIVESBATTLEBOOSTER_SHORT_SPECIAL", 
    "ENHANCEDAIMDRIVES_LONG_SPECIAL", 
    "ENHANCEDAIMDRIVES_NAME", 
    "ENHANCEDAIMDRIVES_TIER1_NAME", 
    "ENHANCEDAIMDRIVES_TIER2_NAME", 
    "ENHANCEDAIMDRIVES_TIER3_NAME", 
    "ENHANCEDBELWILLWASHERS_NAME", 
    "ENHANCEDEXTRAHEALTHRESERVE_ADDITIONAL_DESCR", 
    "ENHANCEDEXTRAHEALTHRESERVE_EFFECT_CHASSISRESTORATION", 
    "ENHANCEDLEVERS_NAME", 
    "ENHANCEDLONGITUDINALTORSIONS_NAME", 
    "ENHANCEDSPRINGS_NAME", 
    "ENHANCEDTORSIONS1T_NAME", 
    "ENHANCEDTORSIONS3T_NAME", 
    "ENHANCEDTORSIONS5T_NAME", 
    "EXAMPLEABILITY_DESCR", 
    "EXAMPLEABILITY_NAME", 
    "EXCELLENTFUEL_ALWAYS", 
    "EXCELLENTFUEL_DESCR", 
    "EXCELLENTFUEL_LONG_SPECIAL", 
    "EXCELLENTFUEL_NAME", 
    "EXCELLENTFUEL_ONUSE", 
    "EXCELLENTFUEL_RESTRICTION", 
    "EXCELLENTFUEL_SHORT_SPECIAL", 
    "EXTRAHEALTHRESERVE_ADDITIONAL_DESCR", 
    "EXTRAHEALTHRESERVE_EFFECT_CHASSISRESTORATION", 
    "EXTRAHEALTHRESERVE_LONG_SPECIAL", 
    "EXTRAHEALTHRESERVE_NAME", 
    "EXTRAHEALTHRESERVE_SHORT_SPECIAL", 
    "EXTRAHEALTHRESERVE_TIER1_NAME", 
    "EXTRAHEALTHRESERVE_TIER2_NAME", 
    "EXTRAHEALTHRESERVE_TIER3_NAME", 
    "FIRECIRCLE_BATTLEDESCR", 
    "FIRECIRCLE_DESCR", 
    "FIRECIRCLE_LONGDESCR", 
    "FIRECIRCLE_NAME", 
    "FIRECIRCLE_SHORTDESCR", 
    "FIREFIGHTINGBATTLEBOOSTER_ACTION_BOOST", 
    "FIREFIGHTINGBATTLEBOOSTER_ACTION_PERK", 
    "FIREFIGHTINGBATTLEBOOSTER_LONG_SPECIAL", 
    "FIREFIGHTINGBATTLEBOOSTER_NAME", 
    "FIREFIGHTINGBATTLEBOOSTER_SHORT_SPECIAL", 
    "FORT_AOE_ARTILLERY_LONGDESCR", 
    "FORT_AOE_ARTILLERY_NAME", 
    "FORT_AOE_ARTILLERY_SHORTDESCR", 
    "FORT_INSPIRE_LONGDESCR", 
    "FORT_INSPIRE_NAME", 
    "FORT_INSPIRE_SHORTDESCR", 
    "FUEL_SYSTEM_REVISION_1_NAME", 
    "GROUSERS_LONG_SPECIAL", 
    "GROUSERS_NAME", 
    "GROUSERS_SHORT_SPECIAL", 
    "GROUSERS_TIER1_NAME", 
    "GROUSERS_TIER2_NAME", 
    "GROUSERS_TIER3_NAME", 
    "GUN_BALANCING_1_NAME", 
    "GUN_BALANCING_2_NAME", 
    "GUN_BARREL_MODIFICATION_1_NAME", 
    "HANDEXTINGUISHERS_ALWAYS", 
    "HANDEXTINGUISHERS_DESCR", 
    "HANDEXTINGUISHERS_LONG_SPECIAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.ARTEFACTS.getCrewActionForBattleBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, crewBoosterName, crewFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.ARTEFACTS"
}

### gui.shared.gui_items.artefacts.ARTEFACTS.getDescriptionForBattleBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, crewBoosterName, crewFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.ARTEFACTS"
}

### gui.shared.gui_items.artefacts.ARTEFACTS.getDeviceGainForBattleBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, boosterName, deviceType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.ARTEFACTS"
}

### gui.shared.gui_items.artefacts.BattleAbility

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_BattleAbility__epicMetaGameCtrl", 
    "_getAltPrice", 
    "_level", 
    "_unlocked", 
    "fullDescription", 
    "getInstalledVehicles", 
    "getSubTypeName", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInstalled", 
    "itemTypeName", 
    "level", 
    "mayInstall", 
    "mayPurchase", 
    "setLevel", 
    "shortDescription", 
    "shortFilterAlert", 
    "userType"
  ], 
  "bases": [
    "gui.shared.gui_items.artefacts.Equipment"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.artefacts.BattleAbility._getAltPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buyPrice, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.artefacts.BattleAbility.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.artefacts.BattleAbility.getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.artefacts.BattleAbility.getSubTypeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.artefacts.BattleAbility.isInOtherLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.artefacts.BattleAbility.isInSetup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.artefacts.BattleAbility.isInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.artefacts.BattleAbility.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.artefacts.BattleAbility.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.artefacts.BattleAbility.mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.artefacts.BattleAbility.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

**Additional Topics:** Battle Logic, User Interface, Store and Purchases

### gui.shared.gui_items.artefacts.BattleAbility.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.artefacts.BattleAbility.shortDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.artefacts.BattleAbility.shortFilterAlert

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.artefacts.BattleAbility.userType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.artefacts.FittingItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 97, 
  "attribute_names": [
    "TARGETS", 
    "_MECHANICS_FACTORY", 
    "_buyPrices", 
    "_compare", 
    "_descriptor", 
    "_fullyConfigured", 
    "_getAltPrice", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_getShortInfoKey", 
    "_inventoryCount", 
    "_isBoughtForAltPrice", 
    "_isEnoughMoney", 
    "_isHidden", 
    "_isInitiallyUnlocked", 
    "_isUnlocked", 
    "_mayConsumeWalletResources", 
    "_mayPurchase", 
    "_rentInfo", 
    "_restoreInfo", 
    "_sellPrices", 
    "_sortByType", 
    "buyPrices", 
    "descriptor", 
    "fullDescription", 
    "fullyConfigured", 
    "getBigHighlightType", 
    "getBigOverlayType", 
    "getBonusIcon", 
    "getBuyPrice", 
    "getConflictedEquipments", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getHighlightType", 
    "getInstalledVehicles", 
    "getMechanics", 
    "getOverlayType", 
    "getParams", 
    "getRentPackage", 
    "getSellPrice", 
    "getShopIcon", 
    "getShortInfo", 
    "getTarget", 
    "icon", 
    "iconSmall", 
    "inventoryCount", 
    "isBoughtForAltPrice", 
    "isCollectible", 
    "isForSale", 
    "isHidden", 
    "isInInventory", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInitiallyUnlocked", 
    "isInstalled", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isRemovable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isSecret", 
    "isUnlocked", 
    "level", 
    "longDescriptionSpecial", 
    "longUserName", 
    "mayInstall", 
    "mayObtainForMoney", 
    "mayObtainWithMoneyExchange", 
    "mayPurchase", 
    "mayPurchaseWithExchange", 
    "mayRemove", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentPrice", 
    "name", 
    "rentInfo", 
    "rentLeftTime", 
    "restoreInfo", 
    "sellPrices", 
    "shortDescription", 
    "shortDescriptionSpecial", 
    "shortUserName", 
    "userName", 
    "userType"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.TARGETS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem._getAltPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buyPrice, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.artefacts.FittingItem._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem._getShortInfoKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem._isEnoughMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.gui_items.artefacts.FittingItem._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.descriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.artefacts.FittingItem.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.fullyConfigured

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.shared.gui_items.artefacts.FittingItem.getBigHighlightType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.getBigOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.getBuyPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.getConflictedEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.artefacts.FittingItem.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.getHighlightType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.artefacts.FittingItem.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.getParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration

### gui.shared.gui_items.artefacts.FittingItem.getSellPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.gui_items.artefacts.FittingItem.getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.getTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.inventoryCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.isBoughtForAltPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.isForSale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.isHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.isInInventory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.isInOtherLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.isInSetup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.isInitiallyUnlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.isInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.gui_items.artefacts.FittingItem.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.gui_items.artefacts.FittingItem.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.isRemovable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** Animation, User Interface

### gui.shared.gui_items.artefacts.FittingItem.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.gui_items.artefacts.FittingItem.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.gui_items.artefacts.FittingItem.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.isUnlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.mayObtainForMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.mayObtainWithMoneyExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.gui_items.artefacts.FittingItem.mayPurchaseWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.gui_items.artefacts.FittingItem.mayRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.gui_items.artefacts.FittingItem.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.gui_items.artefacts.FittingItem.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.rentInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.restoreInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.gui_items.artefacts.FittingItem.sellPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.shortDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.FittingItem.userType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 87, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Timers and Scheduling

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.shared.gui_items.artefacts.ILobbyContext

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

### gui.shared.gui_items.artefacts.ITEM_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 165, 
  "attribute_names": [
    "AMMOBAY_NAME", 
    "BATTLEABILITY_NAME", 
    "BATTLEBOOSTER_NAME", 
    "CHASSIS_DESC", 
    "CHASSIS_NAME", 
    "CHASSIS_TAGS", 
    "CREWSKINS_ITEMTYPE_COMMON", 
    "CREWSKINS_ITEMTYPE_EPIC", 
    "CREWSKINS_ITEMTYPE_RARE", 
    "CUSTOMIZATION_ATTACHMENT", 
    "CUSTOMIZATION_ATTACHMENT_RARITY", 
    "CUSTOMIZATION_CAMOUFLAGE", 
    "CUSTOMIZATION_DECAL", 
    "CUSTOMIZATION_EMBLEM", 
    "CUSTOMIZATION_ENUM", 
    "CUSTOMIZATION_INSCRIPTION", 
    "CUSTOMIZATION_MODIFICATION", 
    "CUSTOMIZATION_OUTFIT", 
    "CUSTOMIZATION_PAINT", 
    "CUSTOMIZATION_PERSONALNUMBER_1", 
    "CUSTOMIZATION_PERSONALNUMBER_2", 
    "CUSTOMIZATION_PERSONALNUMBER_3", 
    "CUSTOMIZATION_PLURAL_ATTACHMENT", 
    "CUSTOMIZATION_PLURAL_CAMOUFLAGE", 
    "CUSTOMIZATION_PLURAL_CUSTOMSTYLE", 
    "CUSTOMIZATION_PLURAL_DECAL", 
    "CUSTOMIZATION_PLURAL_EMBLEM", 
    "CUSTOMIZATION_PLURAL_ENUM", 
    "CUSTOMIZATION_PLURAL_INSCRIPTION", 
    "CUSTOMIZATION_PLURAL_MODIFICATION", 
    "CUSTOMIZATION_PLURAL_OUTFIT", 
    "CUSTOMIZATION_PLURAL_PAINT", 
    "CUSTOMIZATION_PLURAL_PERSONALNUMBER", 
    "CUSTOMIZATION_PLURAL_PROJECTIONDECAL", 
    "CUSTOMIZATION_PLURAL_STATTRACKER", 
    "CUSTOMIZATION_PLURAL_UNCUSTOMSTYLE", 
    "CUSTOMIZATION_PROJECTIONDECAL", 
    "CUSTOMIZATION_STATTRACKER", 
    "CUSTOMIZATION_STYLE", 
    "DUALGUN_NAME", 
    "ENGINE_DESC", 
    "ENGINE_NAME", 
    "ENGINE_TAGS", 
    "EQUIPMENT_DESC", 
    "EQUIPMENT_NAME", 
    "EQUIPMENT_TAGS", 
    "FUELTANK_NAME", 
    "FUEL_TANK_DESC", 
    "FUEL_TANK_NAME", 
    "FUEL_TANK_TAGS", 
    "GUN_DESC", 
    "GUN_NAME", 
    "GUN_TAGS", 
    "MARKER_IGR", 
    "OPTIONALDEVICE_DESC", 
    "OPTIONALDEVICE_NAME", 
    "OPTIONALDEVICE_TAGS", 
    "RADIO_DESC", 
    "RADIO_NAME", 
    "RADIO_TAGS", 
    "SHELL_DIMENSION_INCH", 
    "SHELL_DIMENSION_MM", 
    "SHELL_DIMENSION_SM", 
    "SHELL_KINDSABBREVIATION_ARMOR_PIERCING", 
    "SHELL_KINDSABBREVIATION_ARMOR_PIERCING_CR", 
    "SHELL_KINDSABBREVIATION_ARMOR_PIERCING_HE", 
    "SHELL_KINDSABBREVIATION_ENUM", 
    "SHELL_KINDSABBREVIATION_HIGH_EXPLOSIVE", 
    "SHELL_KINDSABBREVIATION_HOLLOW_CHARGE", 
    "SHELL_KINDS_ARMOR_PIERCING", 
    "SHELL_KINDS_ARMOR_PIERCING_CR", 
    "SHELL_KINDS_ARMOR_PIERCING_HE", 
    "SHELL_KINDS_HIGH_EXPLOSIVE", 
    "SHELL_KINDS_HOLLOW_CHARGE", 
    "SHELL_KINDS_UPPERCASE_ARMOR_PIERCING", 
    "SHELL_KINDS_UPPERCASE_ARMOR_PIERCING_CR", 
    "SHELL_KINDS_UPPERCASE_ARMOR_PIERCING_HE", 
    "SHELL_KINDS_UPPERCASE_HIGH_EXPLOSIVE", 
    "SHELL_KINDS_UPPERCASE_HOLLOW_CHARGE", 
    "SHELL_NAME", 
    "SHOT_DESC", 
    "SHOT_NAME", 
    "SHOT_TAGS", 
    "SURVEYINGDEVICE_NAME", 
    "TANKMAN_GENDER_MAN", 
    "TANKMAN_GENDER_WOMAN", 
    "TANKMAN_ROLES_COMMANDER", 
    "TANKMAN_ROLES_DRIVER", 
    "TANKMAN_ROLES_ENUM", 
    "TANKMAN_ROLES_FEMALE_COMMANDER", 
    "TANKMAN_ROLES_FEMALE_DRIVER", 
    "TANKMAN_ROLES_FEMALE_GUNNER", 
    "TANKMAN_ROLES_FEMALE_LOADER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_COMMANDER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_DRIVER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_GUNNER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_LOADER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_RADIOMAN", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_COMMANDER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_DRIVER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_GUNNER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_LOADER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_RADIOMAN", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_COMMANDER", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_DRIVER", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_GUNNER", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_LOADER", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_RADIOMAN", 
    "TANKMAN_ROLES_FEMALE_RADIOMAN", 
    "TANKMAN_ROLES_GUNNER", 
    "TANKMAN_ROLES_LOADER", 
    "TANKMAN_ROLES_OBJECTIVECASE_COMMANDER", 
    "TANKMAN_ROLES_OBJECTIVECASE_DRIVER", 
    "TANKMAN_ROLES_OBJECTIVECASE_GUNNER", 
    "TANKMAN_ROLES_OBJECTIVECASE_LOADER", 
    "TANKMAN_ROLES_OBJECTIVECASE_RADIOMAN", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_COMMANDER", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_DRIVER", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_GUNNER", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_LOADER", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_RADIOMAN", 
    "TANKMAN_ROLES_POSSESSIVECASE_COMMANDER", 
    "TANKMAN_ROLES_POSSESSIVECASE_DRIVER", 
    "TANKMAN_ROLES_POSSESSIVECASE_GUNNER", 
    "TANKMAN_ROLES_POSSESSIVECASE_LOADER", 
    "TANKMAN_ROLES_POSSESSIVECASE_RADIOMAN", 
    "TANKMAN_ROLES_RADIOMAN", 
    "TANKMAN_SKILLS_ENUM", 
    "TANKMAN_SKILLS_MAIN", 
    "TANKMAN_SKILLS_TYPE_ENUM", 
    "TANKMAN_SKILLS_TYPE_PERK", 
    "TANKMAN_SKILLS_TYPE_PERK_COMMON", 
    "TANKMAN_SKILLS_TYPE_PERK_SHORT", 
    "TANKMAN_SKILLS_TYPE_SKILL", 
    "TANKMAN_SKILLS_TYPE_SKILL_SHORT", 
    "TANKMAN_SKILL_NOT_BE_USED", 
    "TRACK_NAME", 
    "TURRETROTATOR_NAME", 
    "TURRET_DESC", 
    "TURRET_NAME", 
    "TURRET_TAGS", 
    "TWINGUN_NAME", 
    "VEHICLE_DESC", 
    "VEHICLE_NAME", 
    "VEHICLE_TAGS_AT_SPG_DESC", 
    "VEHICLE_TAGS_AT_SPG_NAME", 
    "VEHICLE_TAGS_HEAVY_TANK_DESC", 
    "VEHICLE_TAGS_HEAVY_TANK_NAME", 
    "VEHICLE_TAGS_LIGHT_TANK_DESC", 
    "VEHICLE_TAGS_LIGHT_TANK_NAME", 
    "VEHICLE_TAGS_MEDIUM_TANK_DESC", 
    "VEHICLE_TAGS_MEDIUM_TANK_NAME", 
    "VEHICLE_TAGS_SPG_DESC", 
    "VEHICLE_TAGS_SPG_NAME", 
    "WHEEL_NAME", 
    "customization", 
    "customizationPlural", 
    "shell_kindsabbreviation", 
    "tankman_roles", 
    "tankman_skills", 
    "tankman_skills_type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.ITEM_TYPES.customization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.ITEM_TYPES"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.gui_items.artefacts.ITEM_TYPES.customizationPlural

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.ITEM_TYPES"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.gui_items.artefacts.ITEM_TYPES.shell_kindsabbreviation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.ITEM_TYPES"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.gui_items.artefacts.ITEM_TYPES.tankman_roles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.ITEM_TYPES"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.artefacts.ITEM_TYPES.tankman_skills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.ITEM_TYPES"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.artefacts.ITEM_TYPES.tankman_skills_type

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.ITEM_TYPES"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.artefacts.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.gui_items.artefacts.OptionalDevice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "_GUIEmblemID", 
    "_OptionalDevice__isUpgradeable", 
    "_OptionalDevice__isUpgraded", 
    "_compare", 
    "_getShortInfo", 
    "canUseDemountKit", 
    "getBigOverlayType", 
    "getBonusIcon", 
    "getBonusOverlay", 
    "getDeconstructPrice", 
    "getGUIEmblemID", 
    "getHighlightType", 
    "getInstalledVehicles", 
    "getOverlayIconName", 
    "getOverlayType", 
    "getRemovalPrice", 
    "getUpgradePrice", 
    "hasSimilarDevicesInstalled", 
    "isDeluxe", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInstalled", 
    "isModernized", 
    "isRegular", 
    "isSimilarDevice", 
    "isTrophy", 
    "isUpgradable", 
    "isUpgraded", 
    "level", 
    "mayInstall", 
    "mayPurchaseUpgrade", 
    "mayPurchaseUpgradeWithExchange", 
    "mayRemove", 
    "shortDescription"
  ], 
  "bases": [
    "gui.shared.gui_items.artefacts.RemovableDevice"
  ]
}

### gui.shared.gui_items.artefacts.OptionalDevice._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.canUseDemountKit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.getBigOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.getDeconstructPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.getHighlightType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.getOverlayIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.getRemovalPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.getUpgradePrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.hasSimilarDevicesInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.isDeluxe

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.isInOtherLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.isInSetup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.isInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.isModernized

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.isRegular

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.isSimilarDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.isTrophy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.isUpgradable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.isUpgraded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.mayPurchaseUpgrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.mayPurchaseUpgradeWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.mayRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.shortDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.R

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

### gui.shared.gui_items.artefacts.RES_ICONS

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

### gui.shared.gui_items.artefacts.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.gui_items.artefacts.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.artefacts.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.gui_items.artefacts.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.gui_items.artefacts.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.artefacts.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.gui_items.artefacts.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.artefacts.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Vehicles

### gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Vehicles

### gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, File System and Packages, User Interface, Vehicles

### gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, File System and Packages, User Interface, Vehicles

### gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Vehicles

### gui.shared.gui_items.artefacts.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.gui_items.artefacts.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.gui_items.artefacts.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.gui_items.artefacts.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.artefacts.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.shared.gui_items.artefacts.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.artefacts.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.artefacts.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.artefacts.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface, File System and Packages, Vehicles

### gui.shared.gui_items.artefacts.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.gui_items.artefacts.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.gui_items.artefacts.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.artefacts.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.artefacts.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.artefacts.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.gui_items.artefacts.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.artefacts.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.artefacts.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.artefacts.RemovableDevice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRemovalPrice", 
    "isRemovable"
  ], 
  "bases": [
    "gui.shared.gui_items.artefacts.VehicleArtefact"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RemovableDevice.getRemovalPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.RemovableDevice"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.RemovableDevice.isRemovable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.RemovableDevice"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.SLOT_HIGHLIGHT_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_BIG", 
    "BATTLE_BOOSTER_CREW_REPLACE", 
    "BATTLE_BOOSTER_CREW_REPLACE_BIG", 
    "BATTLE_BOOSTER_NAME", 
    "BUILT_IN_EQUIPMENT", 
    "BUILT_IN_EQUIPMENT_BIG", 
    "EQUIPMENT_MODERNIZED", 
    "EQUIPMENT_MODERNIZED_BIG", 
    "EQUIPMENT_PLUS", 
    "EQUIPMENT_PLUS_BIG", 
    "EQUIPMENT_TROPHY", 
    "EQUIPMENT_TROPHY_BASIC", 
    "EQUIPMENT_TROPHY_BASIC_BIG", 
    "EQUIPMENT_TROPHY_BIG", 
    "EQUIPMENT_TROPHY_UPGRADED", 
    "EQUIPMENT_TROPHY_UPGRADED_BIG", 
    "NO_HIGHLIGHT", 
    "OPTIONAL_DEVICE_NAME", 
    "TOOLTIP_BIG_HIGHLIGHT_PADDING_LEFT", 
    "TOOLTIP_BIG_HIGHLIGHT_PADDING_TOP", 
    "TOOLTIP_BIG_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_BIG_OVERLAY_PADDING_TOP", 
    "TOOLTIP_BUILD_IN_180_X_135_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_BUILD_IN_180_X_135_OVERLAY_PADDING_TOP", 
    "TOOLTIP_HIGHLIGHT_PADDING_LEFT", 
    "TOOLTIP_HIGHLIGHT_PADDING_TOP", 
    "TOOLTIP_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_OVERLAY_PADDING_TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.TAG_BUILTIN_PERK_BOOSTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

builtinPerkBooster

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.gui_items.artefacts.TAG_CREW_BATTLE_BOOSTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

crewSkillBattleBooster

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface

### gui.shared.gui_items.artefacts.TAG_EQUEPMENT_BUILTIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

builtin

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.TAG_NOT_FOR_SALE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

notForSale

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.TAG_OPT_DEVICE_DELUXE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

deluxe

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.TAG_OPT_DEVICE_HIDE_IF_NOT_IN_SHOP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hideIfNotInShop

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.gui_items.artefacts.TAG_OPT_DEVICE_TROPHY_UPGRADED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

trophyUpgraded

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.TOKEN_CREW_PERK_BOOST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

boost

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.gui_items.artefacts.TOKEN_CREW_PERK_REPLACE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

perk

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.gui_items.artefacts.TOKEN_OPT_DEVICE_SIMPLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

simple

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.VehicleArtefact

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_getShortInfo", 
    "crewLevelIncrease", 
    "formattedShortDescription", 
    "getKpi", 
    "getShopIcon", 
    "getVehicleLevelRange", 
    "icon", 
    "isForSale", 
    "isRemovingStun", 
    "isStimulator", 
    "isUpgradable", 
    "level", 
    "tags"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.artefacts.VehicleArtefact._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.VehicleArtefact"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.artefacts.VehicleArtefact.crewLevelIncrease

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.VehicleArtefact"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.gui_items.artefacts.VehicleArtefact.formattedShortDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.VehicleArtefact"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.artefacts.VehicleArtefact.getKpi

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.VehicleArtefact"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.artefacts.VehicleArtefact.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.VehicleArtefact"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.gui_items.artefacts.VehicleArtefact.getVehicleLevelRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.artefacts.VehicleArtefact"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.artefacts.VehicleArtefact.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.VehicleArtefact"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.artefacts.VehicleArtefact.isForSale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.VehicleArtefact"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.artefacts.VehicleArtefact.isRemovingStun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.VehicleArtefact"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.artefacts.VehicleArtefact.isStimulator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.VehicleArtefact"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.artefacts.VehicleArtefact.isUpgradable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.VehicleArtefact"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.artefacts.VehicleArtefact.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.VehicleArtefact"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.artefacts.VehicleArtefact.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.VehicleArtefact"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.artefacts.collectKpi

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.getKpiFormatDescription

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (kpi)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.isSkillLearnt

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skillName, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.gui_items.artefacts.replaceHyphenToUnderscore

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.artefacts.stripColorTagDescrTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.gui_items.artefacts.BattleAbility - **INHERITS** -> gui.shared.gui_items.artefacts.Equipment (Runtime class __bases__)
- gui.shared.gui_items.artefacts.BattleAbility - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.BattleAbility.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.artefacts.BattleAbility - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleAbility.getSubTypeName (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleAbility - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleAbility.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleAbility - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleAbility.setLevel (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleAbility - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleAbility.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleAbility - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleAbility._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleAbility - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.BattleAbility.userType (Runtime property descriptor)
- gui.shared.gui_items.artefacts.BattleAbility - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleAbility.mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleAbility - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.BattleAbility.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.artefacts.BattleAbility - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.BattleAbility.level (Runtime property descriptor)
- gui.shared.gui_items.artefacts.BattleAbility - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.BattleAbility.fullDescription (Runtime property descriptor)
- gui.shared.gui_items.artefacts.BattleAbility - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleAbility.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleAbility - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.BattleAbility.shortFilterAlert (Runtime property descriptor)
- gui.shared.gui_items.artefacts.BattleAbility - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleAbility.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleAbility - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleAbility.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.iconSmall (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.getTarget (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.isRentPromotion (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.longDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.getExtraIconInfo (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.mayRestoreWithExchange (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.mayRestore (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.getBigOverlayType (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.isRented (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.inventoryCount (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.shortDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem._mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.isHidden (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.sellPrices (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.getSellPrice (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.isInitiallyUnlocked (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.isRestorePossible (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.isForSale (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem._isEnoughMoney (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.mayRemove (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.isPremiumIGR (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.name (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.getParams (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.level (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.fullDescription (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.mayObtainWithMoneyExchange (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.isUnlocked (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.descriptor (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.restoreInfo (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.getConflictedEquipments (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.getRentPackage (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.icon (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.isPreviewAllowed (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.getOverlayType (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.isPremium (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.userType (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.rentInfo (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.shortUserName (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.isBoughtForAltPrice (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.getHighlightType (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.isRestoreAvailable (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.fullyConfigured (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.isRemovable (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.longUserName (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.isSecret (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.minRentPrice (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.TARGETS (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.isInInventory (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.mayObtainForMoney (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.getBigHighlightType (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.isRentable (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.getBuyPrice (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.isCollectible (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.userName (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem._getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.rentLeftTime (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem._sortByType (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem._compare (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.getMechanics (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.mayRent (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.FittingItem.buyPrices (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.FittingItem.mayPurchaseWithExchange (Runtime class dictionary)
- gui.shared.gui_items.artefacts - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.artefacts.SLOT_HIGHLIGHT_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.artefacts.ITEM_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.artefacts.ITEM_TYPES - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ITEM_TYPES.customizationPlural (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ITEM_TYPES - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ITEM_TYPES.tankman_skills (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ITEM_TYPES - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ITEM_TYPES.tankman_roles (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ITEM_TYPES - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ITEM_TYPES.customization (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ITEM_TYPES - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ITEM_TYPES.tankman_skills_type (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ITEM_TYPES - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ITEM_TYPES.shell_kindsabbreviation (Runtime class dictionary)
- gui.shared.gui_items.artefacts.VehicleArtefact - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.shared.gui_items.artefacts.VehicleArtefact - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.VehicleArtefact.getKpi (Runtime class dictionary)
- gui.shared.gui_items.artefacts.VehicleArtefact - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.VehicleArtefact.formattedShortDescription (Runtime class dictionary)
- gui.shared.gui_items.artefacts.VehicleArtefact - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.VehicleArtefact.crewLevelIncrease (Runtime property descriptor)
- gui.shared.gui_items.artefacts.VehicleArtefact - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.VehicleArtefact.level (Runtime property descriptor)
- gui.shared.gui_items.artefacts.VehicleArtefact - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.VehicleArtefact.isStimulator (Runtime property descriptor)
- gui.shared.gui_items.artefacts.VehicleArtefact - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.VehicleArtefact.tags (Runtime property descriptor)
- gui.shared.gui_items.artefacts.VehicleArtefact - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.VehicleArtefact.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.VehicleArtefact - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.VehicleArtefact.isRemovingStun (Runtime property descriptor)
- gui.shared.gui_items.artefacts.VehicleArtefact - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.VehicleArtefact.getVehicleLevelRange (Runtime class dictionary)
- gui.shared.gui_items.artefacts.VehicleArtefact - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.VehicleArtefact.isUpgradable (Runtime property descriptor)
- gui.shared.gui_items.artefacts.VehicleArtefact - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.VehicleArtefact._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.artefacts.VehicleArtefact - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.VehicleArtefact.isForSale (Runtime property descriptor)
- gui.shared.gui_items.artefacts.VehicleArtefact - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.VehicleArtefact.icon (Runtime property descriptor)
- gui.shared.gui_items.artefacts - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- gui.shared.gui_items.artefacts.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getResource (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RemovableDevice - **INHERITS** -> gui.shared.gui_items.artefacts.VehicleArtefact (Runtime class __bases__)
- gui.shared.gui_items.artefacts.RemovableDevice - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.RemovableDevice.getRemovalPrice (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RemovableDevice - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.RemovableDevice.isRemovable (Runtime property descriptor)
- gui.shared.gui_items.artefacts - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.gui_items.artefacts - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ARTEFACTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.artefacts.ARTEFACTS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ARTEFACTS.getCrewActionForBattleBooster (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ARTEFACTS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ARTEFACTS.getDeviceGainForBattleBooster (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ARTEFACTS - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ARTEFACTS.getDescriptionForBattleBooster (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice - **INHERITS** -> gui.shared.gui_items.artefacts.RemovableDevice (Runtime class __bases__)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.OptionalDevice.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.OptionalDevice.getOverlayType (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.OptionalDevice.isDeluxe (Runtime property descriptor)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.OptionalDevice.getBonusOverlay (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.OptionalDevice.isTrophy (Runtime property descriptor)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.OptionalDevice.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.OptionalDevice.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.OptionalDevice.getUpgradePrice (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.OptionalDevice.getHighlightType (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.OptionalDevice.canUseDemountKit (Runtime property descriptor)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.OptionalDevice.mayPurchaseUpgrade (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.OptionalDevice.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.OptionalDevice.getBigOverlayType (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.OptionalDevice.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.OptionalDevice.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.OptionalDevice.hasSimilarDevicesInstalled (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.OptionalDevice.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.OptionalDevice.getDeconstructPrice (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.OptionalDevice.mayRemove (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.OptionalDevice.isRegular (Runtime property descriptor)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.OptionalDevice.mayPurchaseUpgradeWithExchange (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.OptionalDevice.isUpgraded (Runtime property descriptor)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.OptionalDevice._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.OptionalDevice.isModernized (Runtime property descriptor)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.OptionalDevice.getOverlayIconName (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.OptionalDevice.isSimilarDevice (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.OptionalDevice.level (Runtime property descriptor)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.OptionalDevice._compare (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.OptionalDevice.getRemovalPrice (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.OptionalDevice.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.OptionalDevice.isUpgradable (Runtime property descriptor)
- gui.shared.gui_items.artefacts.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.update (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.gui_items.artefacts.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment - **INHERITS** -> gui.shared.gui_items.artefacts.VehicleArtefact (Runtime class __bases__)
- gui.shared.gui_items.artefacts.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Equipment.isCrewBooster (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Equipment.isAffectsOnVehicle (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Equipment.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Equipment.getBuiltinPerkBoosterAction (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Equipment.getBuiltinPerkBoosterDescription (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.Equipment.isRemovingStun (Runtime property descriptor)
- gui.shared.gui_items.artefacts.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Equipment.getCrewBoosterDescription (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Equipment.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.Equipment.isBuiltIn (Runtime property descriptor)
- gui.shared.gui_items.artefacts.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Equipment.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Equipment.isBuiltinPerkBooster (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.Equipment.isTrigger (Runtime property descriptor)
- gui.shared.gui_items.artefacts.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Equipment.getAffectedSkillName (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.Equipment.icon (Runtime property descriptor)
- gui.shared.gui_items.artefacts.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Equipment.isHideIfNotInShop (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Equipment.isAffectedSkillLearnt (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Equipment.getHighlightType (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Equipment.getOptDeviceBoosterDescription (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Equipment.isOptionalDeviceCompatible (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Equipment.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Equipment._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Equipment.getCrewBoosterAction (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Equipment.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Equipment.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Equipment.getOptDeviceBoosterGainValue (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.Equipment.defaultLayoutValue (Runtime property descriptor)
- gui.shared.gui_items.artefacts.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Equipment.getConflictedEquipments (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Equipment.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.artefacts - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.shared.gui_items.artefacts.KPI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.artefacts.KPI - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.KPI.name (Runtime property descriptor)
- gui.shared.gui_items.artefacts.KPI - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.KPI.vehicleTypes (Runtime property descriptor)
- gui.shared.gui_items.artefacts.KPI - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.KPI.type (Runtime property descriptor)
- gui.shared.gui_items.artefacts.KPI - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.shared.gui_items.artefacts.KPI - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.KPI.value (Runtime property descriptor)
- gui.shared.gui_items.artefacts.KPI - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.KPI.specValue (Runtime property descriptor)
- gui.shared.gui_items.artefacts.KPI - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.KPI.isDebuff (Runtime property descriptor)
- gui.shared.gui_items.artefacts.KPI - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.KPI.isPositive (Runtime property descriptor)
- gui.shared.gui_items.artefacts.KPI - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.KPI.situational (Runtime property descriptor)
- gui.shared.gui_items.artefacts.KPI - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.KPI.getDescriptionR (Runtime class dictionary)
- gui.shared.gui_items.artefacts.KPI - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.KPI.Type (Runtime class dictionary)
- gui.shared.gui_items.artefacts.KPI - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.KPI.Name (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster - **INHERITS** -> gui.shared.gui_items.artefacts.Equipment (Runtime class __bases__)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.BattleBooster.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleBooster.getOverlayType (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleBooster.getBuiltinPerkBoosterDescription (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.BattleBooster.userType (Runtime property descriptor)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleBooster.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleBooster.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleBooster.isBuiltinPerkBooster (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleBooster.isAffectedSkillLearnt (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleBooster.getHighlightType (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleBooster.isAffectsOnVehicle (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleBooster.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleBooster.getCrewBoosterAction (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleBooster.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleBooster.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleBooster.getAffectedSkillName (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleBooster.getOptDeviceBoosterGainValue (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleBooster.isAffectOnCrewLevel (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleBooster.isHideIfNotInShop (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleBooster.getBuiltinPerkBoosterAction (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleBooster.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleBooster.getAffectedSkillUserName (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleBooster.getCrewBoosterDescription (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleBooster._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.BattleBooster.isForSale (Runtime property descriptor)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleBooster.getCrewBonus (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleBooster.isOptionalDeviceCompatible (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleBooster._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleBooster.getOptDeviceBoosterDescription (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleBooster.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.BattleBooster.isCrewBooster (Runtime class dictionary)
- gui.shared.gui_items.artefacts.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.shared.gui_items.artefacts - **IMPORTS** -> items.artefacts (Runtime module namespace reference)
- gui.shared.gui_items.artefacts.GUI_ITEM_ECONOMY_CODE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.artefacts.GUI_ITEM_ECONOMY_CODE - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.GUI_ITEM_ECONOMY_CODE.isCurrencyError (Runtime class dictionary)
- gui.shared.gui_items.artefacts.GUI_ITEM_ECONOMY_CODE - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.GUI_ITEM_ECONOMY_CODE.getCurrencyError (Runtime class dictionary)
- gui.shared.gui_items.artefacts.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.artefacts.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.artefacts.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Currency.convertExternal (Runtime class dictionary)
- gui.shared.gui_items.artefacts.STORE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.artefacts.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.artefacts.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.Money.gold (Runtime property descriptor)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.getShortage (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.replace (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money._setValue (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.apply (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.Money.eventCoin (Runtime property descriptor)
- gui.shared.gui_items.artefacts.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.Money.equipCoin (Runtime property descriptor)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.iterallitems (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.getNegative (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.hasMoney (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.get (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.Money.bpcoin (Runtime property descriptor)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.replaceAll (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.iteritems (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.copy (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.Money.crystal (Runtime property descriptor)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.getPositive (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.toAbs (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.isDefined (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.makeMoney (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.isCompound (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money._Money__convert (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.isSet (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.Money.currencies (Runtime property descriptor)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.exchange (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.makeFrom (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money._copy (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.toNonNegative (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.toDictsList (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.toSignDict (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.Money.credits (Runtime property descriptor)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.items (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.toDict (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.Money.getSignValue (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ItemPrice - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.artefacts.ItemPrice - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.ItemPrice.price (Runtime property descriptor)
- gui.shared.gui_items.artefacts.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ItemPrice.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ItemPrice.isDefined (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ItemPrice - **DECLARES_PROPERTY** -> gui.shared.gui_items.artefacts.ItemPrice.defPrice (Runtime property descriptor)
- gui.shared.gui_items.artefacts.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.artefacts.ItemPrice.isActionPrice (Runtime class dictionary)