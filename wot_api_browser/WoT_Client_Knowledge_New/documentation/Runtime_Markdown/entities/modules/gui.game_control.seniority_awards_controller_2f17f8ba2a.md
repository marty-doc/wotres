# gui.game_control.seniority_awards_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.seniority_awards_controller
- **Objects:** 335
- **Updated:** 2026-12-02 11:05:31

## Objects

### gui.game_control.seniority_awards_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/seniority_awards_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BigWorld", 
    "CACHE_SYNC_REASON", 
    "CLAIM_REWARD_TIMEOUT", 
    "Configs", 
    "Enum", 
    "Event", 
    "FUNCTIONAL_FLAG", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IEventsCache", 
    "IGlobalListener", 
    "IHangarSpace", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISeniorityAwardsController", 
    "NEWBIE_BULLET_BATTLES_COUNT", 
    "NotificationPriorityLevel", 
    "REG_EXP_QUEST_CATEGORY", 
    "REG_EXP_QUEST_TEST_GROUP", 
    "REG_EXP_QUEST_YEAR_TIER", 
    "SELECT_REWARD_TIMEOUT", 
    "SeniorityAwardsConfig", 
    "SeniorityAwardsController", 
    "SystemMessages", 
    "TRAINING_FLAGS", 
    "TYPE_CHECKING", 
    "VehicleSelectionState", 
    "VehiclesForSelectionState", 
    "WDR_CURRENCY", 
    "Waiting", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "logging", 
    "re", 
    "time_utils", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.CLAIM_REWARD_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

20

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Timers and Scheduling

### gui.game_control.seniority_awards_controller.Configs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.seniority_awards_controller.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.Configs"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.seniority_awards_controller.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Equipment and Consumables, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.game_control.seniority_awards_controller.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.seniority_awards_controller.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

### gui.game_control.seniority_awards_controller.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

### gui.game_control.seniority_awards_controller.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.game_control.seniority_awards_controller.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.game_control.seniority_awards_controller.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.game_control.seniority_awards_controller.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.game_control.seniority_awards_controller.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.game_control.seniority_awards_controller.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.game_control.seniority_awards_controller.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.game_control.seniority_awards_controller.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.game_control.seniority_awards_controller.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.game_control.seniority_awards_controller.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.game_control.seniority_awards_controller.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.seniority_awards_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "claimReward", 
    "claimVehicleRewardTokenPattern", 
    "completedSeniorityAwardsQuests", 
    "config", 
    "getAvailableVehicleSelectionRewards", 
    "getCategoryForQuests", 
    "getSACoin", 
    "getSeniorityLevel", 
    "getTestGroupForQuests", 
    "getVehicleSelectionQuestReward", 
    "getVehicleSelectionRewards", 
    "getVehiclesForSelectionCount", 
    "isAvailable", 
    "isEligibleToReward", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isNeedToShowNotificationBullet", 
    "isNeedToShowRewardNotification", 
    "isNotificationBlocked", 
    "isNotificationClockOn", 
    "isRewardReceived", 
    "isVehicleSelectionAvailable", 
    "isVehicleSelectionQuestCompleted", 
    "markRewardReceived", 
    "maxCategory", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onQuestsReceived", 
    "onUpdated", 
    "onVehicleSelectionChanged", 
    "pendingReminderTimestamp", 
    "rewardCategory", 
    "showRewardHangarNotification", 
    "testGroup", 
    "timeLeft", 
    "vehicleSelectionQuestPattern", 
    "vehicleSelectionQuestPrefix", 
    "vehicleSelectionToken", 
    "yearTier", 
    "yearsInGame"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.claimReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getCategoryForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getSACoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getSeniorityLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (completedQuests, regexp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getTestGroupForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getVehiclesForSelectionCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isEligibleToReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isNeedToShowRewardNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Social Features and Communication

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isNotificationBlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isNotificationClockOn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isRewardReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isVehicleSelectionAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.markRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.maxCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.pendingReminderTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.rewardCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.showRewardHangarNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.testGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.vehicleSelectionToken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.yearTier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.yearsInGame

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.NEWBIE_BULLET_BATTLES_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.seniority_awards_controller.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.NotificationPriorityLevel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.seniority_awards_controller.REG_EXP_QUEST_CATEGORY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

:([Cc][Tt][Gg]\d+)

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.REG_EXP_QUEST_TEST_GROUP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

:([A,a,B,b][T,t])

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.REG_EXP_QUEST_YEAR_TIER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

:([Y, y]\d+):

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.SELECT_REWARD_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

20

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Timers and Scheduling

### gui.game_control.seniority_awards_controller.SeniorityAwardsConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "asDict", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings.SeniorityAwardsConfig"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.seniority_awards_controller.SeniorityAwardsConfig.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.seniority_awards_controller.SeniorityAwardsConfig.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.seniority_awards_controller.SeniorityAwardsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 73, 
  "attribute_names": [
    "_SeniorityAwardsController__c11nService", 
    "_SeniorityAwardsController__cancelClaimTimeout", 
    "_SeniorityAwardsController__clear", 
    "_SeniorityAwardsController__clearCachedValues", 
    "_SeniorityAwardsController__eventsCache", 
    "_SeniorityAwardsController__filterFunc", 
    "_SeniorityAwardsController__hangarSpace", 
    "_SeniorityAwardsController__hasClientTokens", 
    "_SeniorityAwardsController__hideWaiting", 
    "_SeniorityAwardsController__isCustomizationState", 
    "_SeniorityAwardsController__itemsCache", 
    "_SeniorityAwardsController__lobbyContext", 
    "_SeniorityAwardsController__onC11nVisibilityChanged", 
    "_SeniorityAwardsController__onClaimRewardFailed", 
    "_SeniorityAwardsController__onEventsCacheSynced", 
    "_SeniorityAwardsController__onHangarLoaded", 
    "_SeniorityAwardsController__onItemsCacheUpdated", 
    "_SeniorityAwardsController__onSettingsChanged", 
    "_SeniorityAwardsController__onTokensUpdate", 
    "_SeniorityAwardsController__onVehicleSelectionStateChanged", 
    "_SeniorityAwardsController__removeListeners", 
    "_SeniorityAwardsController__scheduleClaimTimeout", 
    "_SeniorityAwardsController__showWaiting", 
    "_SeniorityAwardsController__update", 
    "_SeniorityAwardsController__updateWDRCurrency", 
    "claimReward", 
    "claimVehicleRewardTokenPattern", 
    "completedSeniorityAwardsQuests", 
    "config", 
    "fini", 
    "getAvailableVehicleSelectionRewards", 
    "getCategoryForQuests", 
    "getSACoin", 
    "getSeniorityLevel", 
    "getTestGroupForQuests", 
    "getVehicleSelectionQuestReward", 
    "getVehicleSelectionRewards", 
    "getVehiclesForSelectionCount", 
    "isAvailable", 
    "isEligibleToReward", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isNeedToShowNotificationBullet", 
    "isNeedToShowRewardNotification", 
    "isNotificationBlocked", 
    "isNotificationClockOn", 
    "isRewardReceived", 
    "isVehicleSelectionAvailable", 
    "isVehicleSelectionQuestCompleted", 
    "markRewardReceived", 
    "maxCategory", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onPrbEntitySwitched", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerStateChanged", 
    "pendingReminderTimestamp", 
    "rewardCategory", 
    "showRewardHangarNotification", 
    "testGroup", 
    "timeLeft", 
    "vehicleSelectionQuestPattern", 
    "vehicleSelectionQuestPrefix", 
    "vehicleSelectionToken", 
    "vehiclesForSelection", 
    "yearTier", 
    "yearsInGame"
  ], 
  "bases": [
    "skeletons.gui.game_control.ISeniorityAwardsController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__cancelClaimTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__clearCachedValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__filterFunc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__hasClientTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__hideWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__isCustomizationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onC11nVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInCustomization)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onClaimRewardFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onEventsCacheSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onHangarLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onItemsCacheUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onTokensUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onVehicleSelectionStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__scheduleClaimTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__showWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__updateWDRCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.claimReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.claimVehicleRewardTokenPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.completedSeniorityAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.getAvailableVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.getCategoryForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.getSACoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.getSeniorityLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (completedQuests, regexp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.getTestGroupForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.getVehicleSelectionQuestReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.getVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.getVehiclesForSelectionCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.isEligibleToReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.isNeedToShowNotificationBullet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.isNeedToShowRewardNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Social Features and Communication

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.isNotificationBlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.isNotificationClockOn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.isRewardReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.isVehicleSelectionAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.isVehicleSelectionQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.markRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.maxCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.onUnitPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.pendingReminderTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.rewardCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.showRewardHangarNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.testGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.vehicleSelectionQuestPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.vehicleSelectionQuestPrefix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.vehicleSelectionToken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.vehiclesForSelection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.yearTier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.yearsInGame

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.TRAINING_FLAGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4202496

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.VehicleSelectionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "HAS_CLIENT_TOKENS", 
    "RECEIVED", 
    "SELECTION_FAILED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.seniority_awards_controller.VehicleSelectionState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.VehicleSelectionState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.seniority_awards_controller.VehiclesForSelectionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "STATE_CHANGED", 
    "VEHICLES_CHANGED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.seniority_awards_controller.VehiclesForSelectionState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.VehiclesForSelectionState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.seniority_awards_controller.WDR_CURRENCY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wdrcoin

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.seniority_awards_controller.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seniority_awards_controller.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.seniority_awards_controller.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.game_control.seniority_awards_controller.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.seniority_awards_controller.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.config (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.buyItems (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.fini (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.createCtx (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.getStyles (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.init (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.getPaints (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.getItems (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.getCtx (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ICustomizationService.sellItem (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **INHERITS** -> skeletons.gui.game_control.ISeniorityAwardsController (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.claimReward (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.fini (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__clear (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__updateWDRCurrency (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__hasClientTokens (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.timeLeft (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onSettingsChanged (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__showWaiting (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__filterFunc (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.onDisconnected (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__removeListeners (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.maxCategory (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__scheduleClaimTimeout (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.vehiclesForSelection (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onC11nVisibilityChanged (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__clearCachedValues (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__hideWaiting (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.onUnitPlayerRemoved (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.testGroup (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onVehicleSelectionStateChanged (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__isCustomizationState (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onClaimRewardFailed (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.yearsInGame (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.config (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onHangarLoaded (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.rewardCategory (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.onLobbyInited (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.getSACoin (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__update (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onTokensUpdate (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onEventsCacheSynced (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onItemsCacheUpdated (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.yearTier (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__cancelClaimTimeout (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.isAvailable (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- gui.game_control.seniority_awards_controller - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.game_control.seniority_awards_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.seniority_awards_controller.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.seniority_awards_controller - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.game_control.seniority_awards_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsConfig - **INHERITS** -> helpers.server_settings.SeniorityAwardsConfig (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.SeniorityAwardsConfig - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsConfig.asDict (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsConfig - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.SeniorityAwardsConfig.replace (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.VehiclesForSelectionState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.VehiclesForSelectionState - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.VehiclesForSelectionState._member_type_ (Runtime class dictionary)
- gui.game_control.seniority_awards_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.seniority_awards_controller.VehicleSelectionState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.VehicleSelectionState - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.VehicleSelectionState._member_type_ (Runtime class dictionary)
- gui.game_control.seniority_awards_controller - **IMPORTS** -> re (Runtime module namespace reference)
- gui.game_control.seniority_awards_controller.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getGroups (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.IEventsCache.prefetcher (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.fini (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.IEventsCache.questsProgress (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getCompensation (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.IEventsCache.isStarted (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.start (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.IEventsCache.waitForSync (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.stop (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.init (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.clear (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getRentAction (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getEvents (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getActions (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.update (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getItemAction (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.Enum - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.Enum._member_type_ (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Enum - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.Enum._convert (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.Waiting - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.Waiting.cancelCallback (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.Waiting.isOpened (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.Waiting.rollback (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.Waiting.show (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.Waiting.isResumeLocked (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.Waiting.snapshort (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.Waiting.close (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.Waiting.hide (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.Waiting.resume (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.Waiting.isSuspended (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.Waiting.isVisible (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.Waiting.suspend (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.Waiting.getWaiting (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.Waiting.getWaitingView (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.game_control.seniority_awards_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.seniority_awards_controller.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.NotificationPriorityLevel - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.IHangarSpace.space (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IHangarSpace.init (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IHangarSpace.destroy (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.IHangarSpace.isPremium (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.IHangarSpace.spaceID (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.IHangarSpace.spacePath (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.IHangarSpace.inited (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.seniority_awards_controller.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.game_control.seniority_awards_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.game_control.seniority_awards_controller.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.Configs - **DECLARES_METHOD** -> gui.game_control.seniority_awards_controller.Configs._member_type_ (Runtime class dictionary)
- gui.game_control.seniority_awards_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.game_control.seniority_awards_controller - **IMPORTS** -> Event (Runtime module namespace reference)