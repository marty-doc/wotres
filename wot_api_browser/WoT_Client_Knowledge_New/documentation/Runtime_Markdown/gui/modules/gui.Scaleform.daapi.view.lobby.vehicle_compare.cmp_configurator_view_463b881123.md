# gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view
- **Objects:** 350
- **Updated:** 2026-12-02 11:02:26

## Objects

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 61, 
  "attribute_names": [
    "CREW_SOUND_OVERLAY_SPACE", 
    "CompareInteractingItem", 
    "CrewSkillsManager", 
    "CrewTypes", 
    "EVENT_BUS_SCOPE", 
    "FITTING_MODULES", 
    "FittingSlotVO", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "IGuiLoader", 
    "IItemsCache", 
    "IVehicleComparisonBasket", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "LoadViewEvent", 
    "LobbySubView", 
    "ModuleProcessor", 
    "R", 
    "REQ_CRITERIA", 
    "SFViewLoadParams", 
    "TOOLTIPS_CONSTANTS", 
    "VEHICLE_COMPARE_CONSTANTS", 
    "VEHICLE_FITTING_SLOTS", 
    "VEH_COMPARE", 
    "VIEW_ALIAS", 
    "Vehicle", 
    "VehicleCompareConfiguratorBaseView", 
    "VehicleCompareConfiguratorMain", 
    "VehicleCompareConfiguratorMainMeta", 
    "VehicleCompareConfiguratorView", 
    "VehicleCompareConfiguratorViewMeta", 
    "VehicleCompareParameters", 
    "VehicleState", 
    "_CmpOptDeviceRemover", 
    "_ConfigFittingSlotVO", 
    "_EMPTY_ID", 
    "_SLOT_DATA_INDEXES", 
    "_getSlotDataIndexes", 
    "_getVehicleModulesBySlotType", 
    "_ms", 
    "absolute_import", 
    "adisp_process", 
    "cmp_helpers", 
    "deepcopy", 
    "dependency", 
    "findFirst", 
    "g_cmpConfiguratorVehicle", 
    "getFittingSlotsData", 
    "iteritems", 
    "itervalues", 
    "pushMessagesFromResult", 
    "typing", 
    "vehicle_adjusters", 
    "vehicles"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CompareInteractingItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "clear", 
    "onSelected"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base.InteractingItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CompareInteractingItem.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CompareInteractingItem"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_applyTankmanSkill", 
    "changeCrewSkillLevel", 
    "dispose", 
    "getCrewSkillLevel", 
    "getSelectedSkills", 
    "getVehicle", 
    "recalculateCrewBonuses", 
    "updateSkills"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager._applyTankmanSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, tankmenToUpdate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager.changeCrewSkillLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newSkillsLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager.getCrewSkillLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager.recalculateCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager.updateSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillsByTankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "CREW_AVAILABLE_SKILLS", 
    "CURRENT", 
    "SKILL_100", 
    "SKILL_50", 
    "SKILL_75"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.LoadViewEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.LobbySubView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setEnvironment"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.LobbySubView.setEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.LobbySubView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.TOOLTIPS_CONSTANTS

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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VEHICLE_COMPARE_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "VEHICLE_CMP_ADD_VEHICLE_POPOVER", 
    "VEHICLE_COMPARE_CART_POPOVER", 
    "VEHICLE_COMPARE_PARAMS", 
    "VEHICLE_CONFIGURATOR_EQUIPMENT_WIDGET", 
    "VEHICLE_CONFIGURATOR_MODIFICATIONS_WIDGET", 
    "VEHICLE_CONFIGURATOR_PARAM_RENDERER_LINKAGE", 
    "VEHICLE_CONFIGURATOR_SKILLS_WIDGET", 
    "VEHICLE_CONFIGURATOR_VIEW", 
    "VEHICLE_CONFIGURATOR_VIEW_LINKAGE", 
    "VEHICLE_MODULES_VIEW", 
    "VEHICLE_MODULES_VIEW_LINKAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VEH_COMPARE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 192, 
  "attribute_names": [
    "ADDVEHPOPOVER_BTNADD", 
    "ADDVEHPOPOVER_BTNCANCEL", 
    "ADDVEHPOPOVER_HEADER", 
    "ADDVEHPOPOVER_SHOWONLYMYVAHICLES", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPARE", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPAREDISABLED", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPAREDISABLED_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPAREDISABLED_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPARE_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPARE_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_INHANGAR", 
    "ADDVEHPOPOVER_TOOLTIPS_INHANGAR_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_INHANGAR_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_LEVEL", 
    "ADDVEHPOPOVER_TOOLTIPS_LEVEL_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_LEVEL_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_NATION", 
    "ADDVEHPOPOVER_TOOLTIPS_NATION_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_NATION_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_SELECTVEHICLE", 
    "ADDVEHPOPOVER_TOOLTIPS_SELECTVEHICLE_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_SELECTVEHICLE_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_TITLE", 
    "ADDVEHPOPOVER_TOOLTIPS_TITLE_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_TITLE_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_TYPE", 
    "ADDVEHPOPOVER_TOOLTIPS_TYPE_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_TYPE_HEADER", 
    "ADDVEHPOPOVER_VEHICLENAME", 
    "CARTPOPOVER_CONFIGURATIONTYPE_BASIC", 
    "CARTPOPOVER_CONFIGURATIONTYPE_CURRENT", 
    "CARTPOPOVER_CONFIGURATIONTYPE_CUSTOM", 
    "CARTPOPOVER_CONFIGURATIONTYPE_ENUM", 
    "CARTPOPOVER_CONFIGURATIONTYPE_PREMIUM", 
    "CARTPOPOVER_FULLBASKETCMPBTN_TOOLTIP", 
    "CARTPOPOVER_FULLBASKETCMPBTN_TOOLTIP_ATTENTION", 
    "CARTPOPOVER_FULLBASKETCMPBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_GOTOCOMPAREBTN_LABEL", 
    "CARTPOPOVER_OPENCMPBTN_TOOLTIP", 
    "CARTPOPOVER_OPENCMPBTN_TOOLTIP_BODY", 
    "CARTPOPOVER_OPENCMPBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_REMOVEALLBTN_LABEL", 
    "CARTPOPOVER_REMOVEALLBTN_TOOLTIP", 
    "CARTPOPOVER_REMOVEALLBTN_TOOLTIP_BODY", 
    "CARTPOPOVER_REMOVEALLBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_REMOVEBTNLOCKED_TOOLTIP", 
    "CARTPOPOVER_REMOVEBTNLOCKED_TOOLTIP_BODY", 
    "CARTPOPOVER_REMOVEBTNLOCKED_TOOLTIP_HEADER", 
    "CARTPOPOVER_REMOVEBTN_TOOLTIP", 
    "CARTPOPOVER_REMOVEBTN_TOOLTIP_BODY", 
    "CARTPOPOVER_REMOVEBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_REMOVELOCKEDBTN_TOOLTIP", 
    "CARTPOPOVER_REMOVELOCKEDBTN_TOOLTIP_BODY", 
    "CARTPOPOVER_REMOVELOCKEDBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_SORTING_NATION", 
    "CARTPOPOVER_SORTING_NATION_BODY", 
    "CARTPOPOVER_SORTING_NATION_HEADER", 
    "CARTPOPOVER_SORTING_VEHLVL", 
    "CARTPOPOVER_SORTING_VEHLVL_BODY", 
    "CARTPOPOVER_SORTING_VEHLVL_HEADER", 
    "CARTPOPOVER_SORTING_VEHNAME", 
    "CARTPOPOVER_SORTING_VEHNAME_TOOLTIP", 
    "CARTPOPOVER_SORTING_VEHNAME_TOOLTIP_BODY", 
    "CARTPOPOVER_SORTING_VEHNAME_TOOLTIP_HEADER", 
    "CARTPOPOVER_SORTING_VEHTYPE", 
    "CARTPOPOVER_SORTING_VEHTYPE_BODY", 
    "CARTPOPOVER_SORTING_VEHTYPE_HEADER", 
    "CARTPOPOVER_TITLE", 
    "COMPAREVEHICLEBTN_TOOLTIPS_DISABLEDONSERVER_ATTENTION", 
    "HEADER_CLOSEBTN_LABEL", 
    "MENU_CLONEFORCOMPARE", 
    "MODULESVIEW_CLOSEBTNLABEL", 
    "MODULESVIEW_CLOSEBTNLABEL_TOOLTIP", 
    "MODULESVIEW_CLOSEBTNLABEL_TOOLTIP_BODY", 
    "MODULESVIEW_CLOSEBTNLABEL_TOOLTIP_HEADER", 
    "MODULESVIEW_COMPAREBTNLABEL", 
    "MODULESVIEW_COMPAREBTNLABEL_TOOLTIP", 
    "MODULESVIEW_COMPAREBTNLABEL_TOOLTIP_BODY", 
    "MODULESVIEW_COMPAREBTNLABEL_TOOLTIP_HEADER", 
    "MODULESVIEW_RESETBTNLABEL", 
    "MODULESVIEW_RESETBTNLABEL_TOOLTIP", 
    "MODULESVIEW_RESETBTNLABEL_TOOLTIP_BODY", 
    "MODULESVIEW_RESETBTNLABEL_TOOLTIP_HEADER", 
    "MODULESVIEW_TITLE", 
    "MODULESVIEW_VEHICLESTATUS_INHANGAR", 
    "MODULESVIEW_VEHICLESTATUS_READYTOBUY", 
    "MODULESVIEW_VEHICLESTATUS_READYTORESEARCH", 
    "SKILLSCONF_EMPTY", 
    "SKILLSCONF_EMPTYTOOLTIP_BODY", 
    "SKILLSCONF_EMPTYTOOLTIP_HEADER", 
    "SKILLSCONF_HEADER", 
    "SKILLSELECT_BONUSSKILLS", 
    "SKILLSELECT_BUTTON_ADDTOCOMPARE", 
    "SKILLSELECT_BUTTON_CANCEL", 
    "SKILLSELECT_BUTTON_RESTORE", 
    "SKILLSELECT_MAJORSKILLS", 
    "SKILLSELECT_TOOLTIPHINT", 
    "SKILLSELECT_TOOLTIP_ADDITIONALROLES", 
    "SKILLSELECT_TOOLTIP_GENERALPRINCIPLE", 
    "SKILLSELECT_TOOLTIP_GENERALPRINCIPLEDESCRIPTION", 
    "SKILLSELECT_TOOLTIP_HEADING", 
    "SKILLSELECT_TOOLTIP_ROLES", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE_BODY", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE_HEADER", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_CANNOTADDTOCOMPARE_BODY", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_CANNOTADDTOCOMPARE_HEADER", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED_BODY", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED_HEADER", 
    "TECHTREE_TOOLTIPS_ADDTOCOMPARE", 
    "TECHTREE_TOOLTIPS_ADDTOCOMPARE_BODY", 
    "TECHTREE_TOOLTIPS_ADDTOCOMPARE_HEADER", 
    "VEHCONF_APPLYBTNLABEL", 
    "VEHCONF_BTNCLEANUP", 
    "VEHCONF_CANCELBTNLABEL", 
    "VEHCONF_CANCELBTNLABEL_TOOLTIP", 
    "VEHCONF_CANCELBTNLABEL_TOOLTIP_BODY", 
    "VEHCONF_CANCELBTNLABEL_TOOLTIP_HEADER", 
    "VEHCONF_COMPAREBTNLABEL_TOOLTIP", 
    "VEHCONF_COMPAREBTNLABEL_TOOLTIP_BODY", 
    "VEHCONF_COMPAREBTNLABEL_TOOLTIP_HEADER", 
    "VEHCONF_CONFAVAILABLE", 
    "VEHCONF_DOESNTAFFECT", 
    "VEHCONF_EQUIPMENT", 
    "VEHCONF_HEADER", 
    "VEHCONF_MODIFICATIONS_CHOOSE", 
    "VEHCONF_MODIFICATIONS_TITLE", 
    "VEHCONF_MODULES", 
    "VEHCONF_RESETBTNLABEL", 
    "VEHCONF_RESETBTNLABEL_TOOLTIP", 
    "VEHCONF_RESETBTNLABEL_TOOLTIP_BODY", 
    "VEHCONF_RESETBTNLABEL_TOOLTIP_HEADER", 
    "VEHCONF_TOOLTIPS_BTNCLEANUP", 
    "VEHCONF_TOOLTIPS_BTNCLEANUP_BODY", 
    "VEHCONF_TOOLTIPS_BTNCLEANUP_HEADER", 
    "VEHCONF_TOOLTIPS_CAMOINFO", 
    "VEHCONF_TOOLTIPS_CAMOINFODISABLED_BODY", 
    "VEHCONF_TOOLTIPS_CAMOINFODISABLED_HEADER", 
    "VEHCONF_TOOLTIPS_CAMOTITLE", 
    "VEHCONF_TOOLTIPS_DEFCAMOINFO", 
    "VEHCONF_TOOLTIPS_DEVICENOTAFFECTEDTTC", 
    "VEHCONF_TOOLTIPS_MODIFICATIONS_DESCRIPTION", 
    "VEHCONF_TOOLTIPS_MODIFICATIONS_REMOVE", 
    "VEHCONF_TOOLTIPS_MODIFICATIONS_TITLE", 
    "VEHCONF_TOOLTIPS_REVERTBTN_BODY", 
    "VEHCONF_TOOLTIPS_REVERTBTN_HEADER", 
    "VEHCONF_TOOLTIPS_TOPMODULESLABEL_BODY", 
    "VEHCONF_TOOLTIPS_TOPMODULESLABEL_HEADER", 
    "VEHCONF_TOOLTIPS_TOPMODULESOFF_BODY", 
    "VEHCONF_TOOLTIPS_TOPMODULESOFF_HEADER", 
    "VEHCONF_TOOLTIPS_TOPMODULESON_BODY", 
    "VEHCONF_TOOLTIPS_TOPMODULESON_HEADER", 
    "VEHCONF_TOPMODULESBTNLABEL", 
    "VEHCONF_TOPMODULESLABEL", 
    "VEHICLECOMPAREVIEW_BTNADDVEHICLES", 
    "VEHICLECOMPAREVIEW_CONFIGURATIONTYPE_BASIC", 
    "VEHICLECOMPAREVIEW_CONFIGURATIONTYPE_CURRENT", 
    "VEHICLECOMPAREVIEW_CONFIGURATIONTYPE_CUSTOM", 
    "VEHICLECOMPAREVIEW_CONFIGURE", 
    "VEHICLECOMPAREVIEW_TOHANGAR", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_ADDVEHICLES_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_ADDVEHICLES_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_CONFIGURE_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_CONFIGURE_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_REMOVEALLVEHICLES_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_REMOVEALLVEHICLES_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_REMOVEFROMCOMPARE_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_REMOVEFROMCOMPARE_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_TOHANGAR_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_TOHANGAR_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_TOPREVIEW_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_TOPREVIEW_HEADER", 
    "VEHICLECOMPAREVIEW_TOPPANEL_NOVEHICLE", 
    "VEHICLECOMPAREVIEW_TOPPANEL_PREMIUM", 
    "VEHICLECOMPAREVIEW_TOPPANEL_VEHICLESCOUNT", 
    "VEHICLECOMPAREVIEW_TOPREVIEW", 
    "VEHPREVIEW_COMPAREINFO_ADDTOCOMPARE", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE_BODY", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE_HEADER", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_CANNOTADDTOCOMPARE", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_CANNOTADDTOCOMPARE_BODY", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_CANNOTADDTOCOMPARE_HEADER", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED_BODY", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED_HEADER", 
    "cartpopover_configurationtype"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VEH_COMPARE.cartpopover_configurationtype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VEH_COMPARE"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VIEW_ALIAS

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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle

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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__getStateLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.activeInNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.calcCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getCrewBySkillLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getRentPackageActionPrc

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.installPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isDisabledInPremIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isDisabledInRoaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isModeHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOnlyForComp7Battles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOnlyForEventBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRoleSlotActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRotationApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.modelState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentExpiryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMainMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "as_showViewS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehicleCompareCommonViewMeta.VehicleCompareCommonViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMainMeta.as_showViewS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMainMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_createDataProvider", 
    "_dispose", 
    "_getVehicleCache", 
    "getVehicle", 
    "init"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters._createDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters._getVehicleCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_VehicleState__getDefaultDisabledSwitchesState", 
    "_VehicleState__getDefaultFeaturesState", 
    "_VehicleState__getDefaultPairsState", 
    "_VehicleState__getDefaultUnlocksState", 
    "_disabledSwitches", 
    "_features", 
    "_pairs", 
    "_unlocks", 
    "addDisabledSwitch", 
    "addFeature", 
    "addUnlock", 
    "clean", 
    "disabledSwitches", 
    "features", 
    "getDefaultState", 
    "getPair", 
    "hasFeature", 
    "isEmpty", 
    "isResearchedTree", 
    "isSwitchDisabled", 
    "isUnlocked", 
    "pairs", 
    "removeDisabledSwitch", 
    "removeFeature", 
    "removePair", 
    "removeUnlock", 
    "setPair", 
    "toActionCDs", 
    "toBattleActionCDsPack", 
    "toRawData", 
    "toggleSwitchLayout", 
    "unlocks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState._VehicleState__getDefaultDisabledSwitchesState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState._VehicleState__getDefaultFeaturesState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState._VehicleState__getDefaultPairsState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState._VehicleState__getDefaultUnlocksState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.addDisabledSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.addFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, featureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.addUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.clean

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.disabledSwitches

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.features

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.getDefaultState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.getPair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.hasFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, featureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.isResearchedTree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.isSwitchDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.pairs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.removeDisabledSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.removeFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, featureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.removePair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.removeUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.setPair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID, pairTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.toActionCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.toBattleActionCDsPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.toRawData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.toggleSwitchLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.unlocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view._EMPTY_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view._getVehicleModulesBySlotType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.deepcopy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.getFittingSlotsData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VEHICLE_COMPARE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.typeDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.roleLabel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.radio (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.lastCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._getShortInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isGroupReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.roleActions (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.consumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.settings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.gun (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.initCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.clanLock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.optDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.postProgression (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.tags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._buildCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.searchableUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isSelected (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.mayRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.miscAttrs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.setOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isEvent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isPurchased (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.chassis (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.bonuses (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.buyPrices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.canSell (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isWotPlus (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.turret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isInBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.lock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isCollectible (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.type (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.engine (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isInUnit (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.iconContour (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.battleBoosters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.repairCost (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.setupLayouts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getMechanics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.discountPercentage (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasConsumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isScout (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.restorePrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.longUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isXPToTman (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.setCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.typeUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.clearCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isFavorite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.iconSmall (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasLockMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isObserver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.unlockedBy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.canTradeIn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isExternalRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isBroken (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.crew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRented (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isSecret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentCompensation (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.name (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.level (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.canTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getRentPackage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.groupIDs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isTelecom (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.health (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.invID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRentable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasShells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._getDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isFullyElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.modules (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.outfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.iconUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.minRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getShopIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.xp (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.shells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isDisabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.mayRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isCrewFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAlive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.compactDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.battleAbilities (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.fuelTank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.fullDescription (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.copyCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.crewIndices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._sortByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.modelState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.role (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isModeHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.minRentPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.icon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.installPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.shortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.LobbySubView - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.LobbySubView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.LobbySubView.setEnvironment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager._applyTankmanSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager.dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager.recalculateCrewBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager.updateSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager.getVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager.getSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager.changeCrewSkillLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager.getCrewSkillLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CompareInteractingItem - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.base.InteractingItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CompareInteractingItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CompareInteractingItem.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMainMeta - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehicleCompareCommonViewMeta.VehicleCompareCommonViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMainMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMainMeta.as_showViewS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.removeDisabledSwitch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.features (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState._VehicleState__getDefaultDisabledSwitchesState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState._VehicleState__getDefaultUnlocksState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.addFeature (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState._VehicleState__getDefaultPairsState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.getDefaultState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.isResearchedTree (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.removePair (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.addDisabledSwitch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.isSwitchDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.toActionCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.removeUnlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.toggleSwitchLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.isEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.hasFeature (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.setPair (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.isUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.toRawData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.addUnlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.unlocks (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.getPair (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.disabledSwitches (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.pairs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.removeFeature (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.toBattleActionCDsPack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.clean (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState._VehicleState__getDefaultFeaturesState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters.getVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters._getVehicleCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters._createDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VEH_COMPARE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VEH_COMPARE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VEH_COMPARE.cartpopover_configurationtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.LoadViewEvent - **INHERITS** -> gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view._ConfigFittingSlotVO - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.fitting_slot_vo.FittingSlotVO (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.FittingSlotVO - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.FittingSlotVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.FittingSlotVO._prepareModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_base.VehicleCompareConfiguratorBaseView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.as_disableCamoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.as_setAmmoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.as_setSelectedAmmoIndexS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.selectShell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.as_setDevicesDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.toggleTopModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.showModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.removeDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.as_setCamoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.as_setTopModulesSelectedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.as_setIsPostProgressionEnabledS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.camoSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.ModuleProcessor - **INHERITS** -> gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.ModuleProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.ModuleProcessor._formMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.ModuleProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.ModuleProcessor._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.ModuleProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.ModuleProcessor._getMsgCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorBaseViewMeta.VehicleCompareConfiguratorBaseViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.setContainer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onModulesUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onShow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView._init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onResetToDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onCrewLevelUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onShellsUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onBasketParametersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onOptDeviceUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onEquipmentUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onCrewSkillUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onCamouflageUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView._VehicleCompareConfiguratorBaseView__tryToInit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onPostProgressionUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onBattleBoosterUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorViewMeta.VehicleCompareConfiguratorViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView._VehicleCompareConfiguratorView__updateShellSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView._VehicleCompareConfiguratorView__updateSlotsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onCrewSkillUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView._init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onResetToDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.installDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onCrewLevelUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onShellsUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.resetConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView._VehicleCompareConfiguratorView__isChoiceOfModulesAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onBasketParametersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.toggleTopModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.removeDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onOptDeviceUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onCloseView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView._VehicleCompareConfiguratorView__updateControlBtns (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView._VehicleCompareConfiguratorView__updateSkillsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onCamouflageUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onEquipmentUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onModulesUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.applyConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onChangeDynSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onPostProgressionUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.showModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onBattleBoosterUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView._VehicleCompareConfiguratorView__updateParametersView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view - **IMPORTS** -> gui.shared.gui_items.vehicle_adjusters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view._CmpOptDeviceRemover - **INHERITS** -> gui.shared.gui_items.processors.module.ModuleProcessor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view._CmpOptDeviceRemover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view._CmpOptDeviceRemover._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view._CmpOptDeviceRemover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view._CmpOptDeviceRemover._getMsgCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **INHERITS** -> gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta.VehicleCompareConfiguratorMainMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__recalculateCrewBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.setModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.getCrewSkillsManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__canClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.getCurrentVehicleItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.as_showViewS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.isCurrentVehicleModified (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__installPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.getCurrentVehicleCopy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__updateSelectedShell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.isCamouflageSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__onBasketStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.installEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.swapOptionalDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.removePostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.isDifferentWithInitialBasketVeh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__getStockModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__installEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__notifyViews (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.installBattleBooster (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__installBattleBooster (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.installOptionalDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.isTopModulesSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.getCurrentShellIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.removeBattleBooster (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.selectCrewSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__isHasDifferences (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__checkAndRemoveIncompatibleEquipments (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.getBasketVehCmpData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.getCurrentVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__onBasketParametersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.selectCamouflage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.resetCrewSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.applyNewParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.installPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.removeEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.changeDynRoleSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.swapEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.resetToDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.selectShell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.getCurrentCrewSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__getTopModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.getCurrentCrewSkillLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.selectTopModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.getInitialVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.removeOptionalDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__launchOptDeviceRemoving (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.SFViewLoadParams.uiImpl (Runtime property descriptor)