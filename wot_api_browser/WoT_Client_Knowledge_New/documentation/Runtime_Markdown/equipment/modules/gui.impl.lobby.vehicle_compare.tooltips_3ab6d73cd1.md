# gui.impl.lobby.vehicle_compare.tooltips

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.vehicle_compare.tooltips
- **Objects:** 54
- **Updated:** 2026-12-02 11:14:04

## Objects

### gui.impl.lobby.vehicle_compare.tooltips

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/vehicle_compare/tooltips.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BattleBoostersTooltipBuilder", 
    "CMP_PANEL_SLOT_TOOLTIPS", 
    "CmpBattleBoostersTooltipBuilder", 
    "CmpCamouflageTooltipBuilder", 
    "CmpConsumableToolitpBuilder", 
    "CmpOptDeviceTooltipBuilder", 
    "CmpShellTooltipBuilder", 
    "ConsumableToolitpBuilder", 
    "IItemsCache", 
    "OptDeviceTooltipBuilder", 
    "ShellTooltipBuilder", 
    "TOOLTIPS_CONSTANTS", 
    "TankSetupConstants", 
    "VEH_COMPARE", 
    "cmp_helpers", 
    "createTooltipData", 
    "dependency", 
    "getCmpSlotTooltipData", 
    "getSlotTooltipData", 
    "makeTooltip"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.BattleBoostersTooltipBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_BattleBoostersTooltipBuilder__loadoutController", 
    "_getInSlotTooltipAlias", 
    "_getSlotItem", 
    "_getTooltipSpecialAlias", 
    "getEmptyTooltip", 
    "getVehicle", 
    "itemsCache"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder"
  ]
}

### gui.impl.lobby.vehicle_compare.tooltips.BattleBoostersTooltipBuilder._getInSlotTooltipAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.BattleBoostersTooltipBuilder"
}

### gui.impl.lobby.vehicle_compare.tooltips.BattleBoostersTooltipBuilder._getSlotItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.BattleBoostersTooltipBuilder"
}

### gui.impl.lobby.vehicle_compare.tooltips.BattleBoostersTooltipBuilder._getTooltipSpecialAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.BattleBoostersTooltipBuilder"
}

### gui.impl.lobby.vehicle_compare.tooltips.BattleBoostersTooltipBuilder.getEmptyTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.BattleBoostersTooltipBuilder"
}

### gui.impl.lobby.vehicle_compare.tooltips.BattleBoostersTooltipBuilder.getVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.BattleBoostersTooltipBuilder"
}

### gui.impl.lobby.vehicle_compare.tooltips.CmpBattleBoostersTooltipBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getInSlotTooltipAlias", 
    "_getTooltipSpecialAlias", 
    "itemsCache"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder"
  ]
}

### gui.impl.lobby.vehicle_compare.tooltips.CmpBattleBoostersTooltipBuilder._getInSlotTooltipAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.CmpBattleBoostersTooltipBuilder"
}

### gui.impl.lobby.vehicle_compare.tooltips.CmpBattleBoostersTooltipBuilder._getTooltipSpecialAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.CmpBattleBoostersTooltipBuilder"
}

### gui.impl.lobby.vehicle_compare.tooltips.CmpCamouflageTooltipBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getPanelSlotTooltip", 
    "getTooltipData", 
    "getVehicle", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.CmpCamouflageTooltipBuilder.getPanelSlotTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.CmpCamouflageTooltipBuilder"
}

**Additional Topics:** Vehicle Customization, User Interface, Detection and Visibility, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.CmpCamouflageTooltipBuilder.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.CmpCamouflageTooltipBuilder"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.CmpCamouflageTooltipBuilder.getVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.CmpCamouflageTooltipBuilder"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.CmpConsumableToolitpBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getTooltipSpecialAlias", 
    "_itemsCache", 
    "getTooltipData"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.CmpConsumableToolitpBuilder._getTooltipSpecialAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.CmpConsumableToolitpBuilder"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.CmpConsumableToolitpBuilder.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, slotID, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.CmpConsumableToolitpBuilder"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.CmpOptDeviceTooltipBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getInSlotTooltipAlias", 
    "_getTooltipSpecialAlias"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.CmpOptDeviceTooltipBuilder._getInSlotTooltipAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.CmpOptDeviceTooltipBuilder"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.CmpOptDeviceTooltipBuilder._getTooltipSpecialAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.CmpOptDeviceTooltipBuilder"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.CmpShellTooltipBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getTooltipSpecialAlias", 
    "getPanelSlotTooltip", 
    "itemsCache"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder"
  ]
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.CmpShellTooltipBuilder._getTooltipSpecialAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.CmpShellTooltipBuilder"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.CmpShellTooltipBuilder.getPanelSlotTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, slotID, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.CmpShellTooltipBuilder"
}

**Additional Topics:** User Interface, Ballistics and Shells, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.ConsumableToolitpBuilder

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

### gui.impl.lobby.vehicle_compare.tooltips.ConsumableToolitpBuilder._getSlotItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.ConsumableToolitpBuilder"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.ConsumableToolitpBuilder.getEmptyTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.ConsumableToolitpBuilder"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.ConsumableToolitpBuilder.getVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.ConsumableToolitpBuilder"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.IItemsCache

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

### gui.impl.lobby.vehicle_compare.tooltips.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.OptDeviceTooltipBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_OptDeviceTooltipBuilder__loadoutController", 
    "_getInSlotTooltipAlias", 
    "_getSlotItem", 
    "getEmptyTooltip", 
    "getVehicle"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.OptDeviceTooltipBuilder._getInSlotTooltipAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.OptDeviceTooltipBuilder"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.OptDeviceTooltipBuilder._getSlotItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.OptDeviceTooltipBuilder"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.OptDeviceTooltipBuilder.getEmptyTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, slotID, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.OptDeviceTooltipBuilder"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.OptDeviceTooltipBuilder.getVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.OptDeviceTooltipBuilder"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.ShellTooltipBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ShellTooltipBuilder__loadoutController", 
    "_getInSlotTooltipAlias", 
    "_getSlotItem", 
    "_getTooltipSpecialAlias", 
    "getVehicle", 
    "itemsCache"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder"
  ]
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.ShellTooltipBuilder._getInSlotTooltipAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.ShellTooltipBuilder"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.ShellTooltipBuilder._getSlotItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.ShellTooltipBuilder"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.ShellTooltipBuilder._getTooltipSpecialAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.ShellTooltipBuilder"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.ShellTooltipBuilder.getVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.ShellTooltipBuilder"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.TOOLTIPS_CONSTANTS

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

### gui.impl.lobby.vehicle_compare.tooltips.TankSetupConstants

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

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.vehicle_compare.tooltips.TankSetupConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.TankSetupConstants"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.vehicle_compare.tooltips.VEH_COMPARE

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

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.VEH_COMPARE.cartpopover_configurationtype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.tooltips.VEH_COMPARE"
}

**Additional Topics:** Resources and Configuration, User Interface, Vehicles, XML and Game Configuration

### gui.impl.lobby.vehicle_compare.tooltips.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.getCmpSlotTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.getSlotTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.tooltips.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.impl.lobby.vehicle_compare.tooltips.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.tooltips.VEH_COMPARE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.tooltips.VEH_COMPARE - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.VEH_COMPARE.cartpopover_configurationtype (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.tooltips.TankSetupConstants - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.ConsumableToolitpBuilder - **INHERITS** -> gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.tooltips.ConsumableToolitpBuilder - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.ConsumableToolitpBuilder._getSlotItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.ConsumableToolitpBuilder - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.ConsumableToolitpBuilder.getVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.ConsumableToolitpBuilder - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.ConsumableToolitpBuilder.getEmptyTooltip (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.CmpCamouflageTooltipBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.tooltips.CmpCamouflageTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.CmpCamouflageTooltipBuilder.getPanelSlotTooltip (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.CmpCamouflageTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.CmpCamouflageTooltipBuilder.getVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.CmpCamouflageTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.CmpCamouflageTooltipBuilder.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.tooltips.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.tooltips.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.tooltips.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.tooltips.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.tooltips.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.tooltips.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.tooltips.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers (Runtime module namespace reference)
- gui.impl.lobby.vehicle_compare.tooltips.BattleBoostersTooltipBuilder - **INHERITS** -> gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.tooltips.BattleBoostersTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.BattleBoostersTooltipBuilder._getSlotItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.BattleBoostersTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.BattleBoostersTooltipBuilder.getEmptyTooltip (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.BattleBoostersTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.BattleBoostersTooltipBuilder._getInSlotTooltipAlias (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.BattleBoostersTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.BattleBoostersTooltipBuilder._getTooltipSpecialAlias (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.BattleBoostersTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.BattleBoostersTooltipBuilder.getVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.OptDeviceTooltipBuilder - **INHERITS** -> gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.tooltips.OptDeviceTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.OptDeviceTooltipBuilder._getSlotItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.OptDeviceTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.OptDeviceTooltipBuilder.getVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.OptDeviceTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.OptDeviceTooltipBuilder._getInSlotTooltipAlias (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.OptDeviceTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.OptDeviceTooltipBuilder.getEmptyTooltip (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.ShellTooltipBuilder - **INHERITS** -> gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.tooltips.ShellTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.ShellTooltipBuilder._getSlotItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.ShellTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.ShellTooltipBuilder.getVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.ShellTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.ShellTooltipBuilder._getInSlotTooltipAlias (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.ShellTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.ShellTooltipBuilder._getTooltipSpecialAlias (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.vehicle_compare.tooltips.CmpConsumableToolitpBuilder - **INHERITS** -> gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.tooltips.CmpConsumableToolitpBuilder - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.CmpConsumableToolitpBuilder._getTooltipSpecialAlias (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.CmpConsumableToolitpBuilder - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.CmpConsumableToolitpBuilder.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.CmpOptDeviceTooltipBuilder - **INHERITS** -> gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.tooltips.CmpOptDeviceTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.CmpOptDeviceTooltipBuilder._getInSlotTooltipAlias (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.CmpOptDeviceTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.CmpOptDeviceTooltipBuilder._getTooltipSpecialAlias (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.CmpBattleBoostersTooltipBuilder - **INHERITS** -> gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.tooltips.CmpBattleBoostersTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.CmpBattleBoostersTooltipBuilder._getTooltipSpecialAlias (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.CmpBattleBoostersTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.CmpBattleBoostersTooltipBuilder._getInSlotTooltipAlias (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.CmpShellTooltipBuilder - **INHERITS** -> gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.tooltips.CmpShellTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.CmpShellTooltipBuilder.getPanelSlotTooltip (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.tooltips.CmpShellTooltipBuilder - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.tooltips.CmpShellTooltipBuilder._getTooltipSpecialAlias (Runtime class dictionary)