# gui.Scaleform.framework.tooltip_mgr

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.framework.tooltip_mgr
- **Objects:** 91
- **Updated:** 2026-12-02 11:03:30

## Objects

### gui.Scaleform.framework.tooltip_mgr

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/framework/tooltip_mgr.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "BigWorld", 
    "EventManager", 
    "IAppLoader", 
    "IGuiLoader", 
    "InputHandler", 
    "Keys", 
    "LIVE_REGION_COLOR", 
    "LOADING_REGION_COLOR", 
    "SafeEvent", 
    "SequenceIDGenerator", 
    "SoftException", 
    "TOOLTIPS_CONSTANTS", 
    "ToolTip", 
    "ToolTipInfo", 
    "ToolTipMgrMeta", 
    "ViewStatus", 
    "_TOOLTIP_VARIANT_COMPLEX", 
    "_TOOLTIP_VARIANT_TYPED", 
    "_TOOLTIP_VARIANT_WULF", 
    "_id_generator", 
    "_logger", 
    "absolute_import", 
    "builders", 
    "dependency", 
    "events", 
    "g_playerEvents", 
    "getargspec", 
    "itertools", 
    "logging", 
    "namedtuple", 
    "uniprof"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.tooltip_mgr.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.tooltip_mgr.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.EventManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.tooltip_mgr.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.Scaleform.framework.tooltip_mgr.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.Scaleform.framework.tooltip_mgr.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.framework.tooltip_mgr.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.IGuiLoader"
}

### gui.Scaleform.framework.tooltip_mgr.LIVE_REGION_COLOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

9611473

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.LOADING_REGION_COLOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

12757201

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.SafeEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "Event.Event"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.tooltip_mgr.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.SoftException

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.framework.tooltip_mgr.TOOLTIPS_CONSTANTS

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

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_ToolTip__cacheTooltipData", 
    "_ToolTip__destroyTooltipWindow", 
    "_ToolTip__onAccountBecomeNonPlayer", 
    "_ToolTip__onAppCreating", 
    "_ToolTip__onGUISpaceEntered", 
    "_dispose", 
    "_onWulfWindowStatusChanged", 
    "_populate", 
    "appLoader", 
    "getTypedTooltipDefaultBuildArgs", 
    "gui", 
    "handleKeyEvent", 
    "hide", 
    "isReadyToHandleKey", 
    "isSupportAdvanced", 
    "onCreateComplexTooltip", 
    "onCreateTypedTooltip", 
    "onCreateWulfTooltip", 
    "onHideTooltip", 
    "show", 
    "tooltipWindow"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.ToolTipMgrMeta.ToolTipMgrMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTip._ToolTip__cacheTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipType, tooltipID, args, stateType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTip"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTip._ToolTip__destroyTooltipWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTip"
}

### gui.Scaleform.framework.tooltip_mgr.ToolTip._ToolTip__onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTip"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTip._ToolTip__onAppCreating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTip"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTip._ToolTip__onGUISpaceEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTip"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTip._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTip"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTip._onWulfWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTip"
}

### gui.Scaleform.framework.tooltip_mgr.ToolTip._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTip"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTip.getTypedTooltipDefaultBuildArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTip"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTip.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### gui.Scaleform.framework.tooltip_mgr.ToolTip.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTip"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTip.isReadyToHandleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTip"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTip.isSupportAdvanced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTip"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTip.onCreateComplexTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipId, stateType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTip"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTip.onCreateTypedTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipType, args, stateType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTip"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTip.onCreateWulfTooltip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTip"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTip.onHideTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTip"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTip.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, linkage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTip"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTip.tooltipWindow

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTip"
}

### gui.Scaleform.framework.tooltip_mgr.ToolTipInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ToolTipInfo(id, region, name)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "id", 
    "name", 
    "region"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTipInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTipInfo"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTipInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ToolTipInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTipInfo"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTipInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ToolTipInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTipInfo"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTipInfo.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTipInfo"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTipInfo.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTipInfo"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTipInfo.region

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTipInfo"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTipMgrMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "as_hideS", 
    "as_showS", 
    "onCreateComplexTooltip", 
    "onCreateTypedTooltip", 
    "onCreateWulfTooltip", 
    "onHideTooltip"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTipMgrMeta.as_hideS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTipMgrMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTipMgrMeta.as_showS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTipMgrMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTipMgrMeta.onCreateComplexTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipId, stateType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTipMgrMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTipMgrMeta.onCreateTypedTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipType, args, stateType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTipMgrMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTipMgrMeta.onCreateWulfTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipType, args, x, y)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTipMgrMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ToolTipMgrMeta.onHideTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.tooltip_mgr.ToolTipMgrMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.ViewStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.framework.tooltip_mgr._TOOLTIP_VARIANT_COMPLEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

complex

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr._TOOLTIP_VARIANT_TYPED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

typed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr._TOOLTIP_VARIANT_WULF

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wulf

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr._id_generator

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_SequenceIDGenerator__lowBound", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SequenceIDGenerator__sequenceID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SequenceIDGenerator__highBound", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "ids_generators.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.framework.tooltip_mgr.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.tooltip_mgr.getargspec

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.tooltip_mgr.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.Scaleform.framework.tooltip_mgr - **IMPORTS** -> gui.InputHandler (Runtime module namespace reference)
- gui.Scaleform.framework.tooltip_mgr.ToolTip - **INHERITS** -> gui.Scaleform.framework.entities.abstract.ToolTipMgrMeta.ToolTipMgrMeta (Runtime class __bases__)
- gui.Scaleform.framework.tooltip_mgr.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.ToolTip.onCreateComplexTooltip (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.ToolTip.handleKeyEvent (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.ToolTip.show (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.ToolTip.onHideTooltip (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.ToolTip._populate (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.ToolTip._dispose (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.ToolTip.isReadyToHandleKey (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.ToolTip._ToolTip__onAppCreating (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.ToolTip._ToolTip__destroyTooltipWindow (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.ToolTip._ToolTip__onGUISpaceEntered (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.ToolTip.hide (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.ToolTip._ToolTip__onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.ToolTip - **DECLARES_PROPERTY** -> gui.Scaleform.framework.tooltip_mgr.ToolTip.tooltipWindow (Runtime property descriptor)
- gui.Scaleform.framework.tooltip_mgr.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.ToolTip._onWulfWindowStatusChanged (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.ToolTip.getTypedTooltipDefaultBuildArgs (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.ToolTip.onCreateWulfTooltip (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.ToolTip.isSupportAdvanced (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.ToolTip.onCreateTypedTooltip (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.ToolTip._ToolTip__cacheTooltipData (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.framework.tooltip_mgr.ToolTipMgrMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.framework.tooltip_mgr.ToolTipMgrMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.ToolTipMgrMeta.onCreateComplexTooltip (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.ToolTipMgrMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.ToolTipMgrMeta.as_hideS (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.ToolTipMgrMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.ToolTipMgrMeta.onHideTooltip (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.ToolTipMgrMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.ToolTipMgrMeta.onCreateWulfTooltip (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.ToolTipMgrMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.ToolTipMgrMeta.onCreateTypedTooltip (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.ToolTipMgrMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.ToolTipMgrMeta.as_showS (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.SafeEvent - **INHERITS** -> Event.Event (Runtime class __bases__)
- gui.Scaleform.framework.tooltip_mgr.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.tooltip_mgr.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.IAppLoader.changeSpace (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.IAppLoader.createBattle (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.IAppLoader.attachCursor (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.IAppLoader.fini (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.IAppLoader.createLobby (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.IAppLoader.detachCursor (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.IAppLoader.showLobby (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.IAppLoader.syncCursor (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.IAppLoader.init (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.IAppLoader.getApp (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.IAppLoader.handleKey (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr - **IMPORTS** -> helpers.uniprof (Runtime module namespace reference)
- gui.Scaleform.framework.tooltip_mgr.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.tooltip_mgr.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.Scaleform.framework.tooltip_mgr.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.Scaleform.framework.tooltip_mgr.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.SequenceIDGenerator.max (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.SequenceIDGenerator.next (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.Scaleform.framework.tooltip_mgr.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.Scaleform.framework.tooltip_mgr - **EXPOSES_RUNTIME_INSTANCE** -> ids_generators.SequenceIDGenerator (Instance found in module global namespace)
- gui.Scaleform.framework.tooltip_mgr.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.framework.tooltip_mgr - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.framework.tooltip_mgr.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.tooltip_mgr.EventManager - **DECLARES_PROPERTY** -> gui.Scaleform.framework.tooltip_mgr.EventManager.hasAnyListener (Runtime property descriptor)
- gui.Scaleform.framework.tooltip_mgr.EventManager - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.EventManager.clear (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.EventManager - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.EventManager.register (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr - **IMPORTS** -> Keys (Runtime module namespace reference)
- gui.Scaleform.framework.tooltip_mgr.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.tooltip_mgr.ToolTipInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.framework.tooltip_mgr.ToolTipInfo - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.ToolTipInfo._make (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.ToolTipInfo - **DECLARES_PROPERTY** -> gui.Scaleform.framework.tooltip_mgr.ToolTipInfo.region (Runtime property descriptor)
- gui.Scaleform.framework.tooltip_mgr.ToolTipInfo - **DECLARES_PROPERTY** -> gui.Scaleform.framework.tooltip_mgr.ToolTipInfo.id (Runtime property descriptor)
- gui.Scaleform.framework.tooltip_mgr.ToolTipInfo - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.ToolTipInfo._replace (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.ToolTipInfo - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.ToolTipInfo._asdict (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.ToolTipInfo - **DECLARES_PROPERTY** -> gui.Scaleform.framework.tooltip_mgr.ToolTipInfo.name (Runtime property descriptor)
- gui.Scaleform.framework.tooltip_mgr - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.framework.tooltip_mgr - **IMPORTS** -> future.moves.itertools (Runtime module namespace reference)
- gui.Scaleform.framework.tooltip_mgr.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.tooltip_mgr - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.framework.tooltip_mgr.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.tooltip_mgr.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.tooltip_mgr.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.framework.tooltip_mgr.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.tooltip_mgr.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.framework.tooltip_mgr.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.tooltip_mgr.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.framework.tooltip_mgr.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.tooltip_mgr.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.framework.tooltip_mgr.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.tooltip_mgr.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.framework.tooltip_mgr.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.tooltip_mgr.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.framework.tooltip_mgr.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.tooltip_mgr.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.framework.tooltip_mgr.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.tooltip_mgr.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.framework.tooltip_mgr.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.tooltip_mgr.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.framework.tooltip_mgr.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.tooltip_mgr.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.framework.tooltip_mgr - **IMPORTS** -> gui.shared.tooltips.builders (Runtime module namespace reference)
- gui.Scaleform.framework.tooltip_mgr - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.framework.tooltip_mgr - **IMPORTS** -> BigWorld (Runtime module namespace reference)