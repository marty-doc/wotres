# gui.impl.lobby.platoon.view.platoon_members_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.platoon.view.platoon_members_view
- **Objects:** 350
- **Updated:** 2026-12-02 11:13:05

## Objects

### gui.impl.lobby.platoon.view.platoon_members_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    "AlertTooltip", 
    "BackportContextMenuWindow", 
    "Badge", 
    "BattleRoyaleMembersView", 
    "BigWorld", 
    "BonusCapsConst", 
    "BonusModel", 
    "BonusState", 
    "CONTEXT_MENU_HANDLER_TYPE", 
    "CTRL_ENTITY_TYPE", 
    "CallbackDelayer", 
    "ChannelCarouselEvent", 
    "ChatSubview", 
    "Configs", 
    "EVENT_BUS_SCOPE", 
    "Enum", 
    "EpicMembersView", 
    "EventMembersView", 
    "IBattleRoyaleController", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "IPlatoonController", 
    "MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES", 
    "MapboxMembersView", 
    "MembersWindow", 
    "MembersWindowModel", 
    "PLAYER_GUI_STATUS", 
    "PREBATTLE_ALIASES", 
    "PROTO_TYPE", 
    "PrebattleTypes", 
    "PreloadableWindow", 
    "PremiumConfigs", 
    "R", 
    "REQUEST_TYPE", 
    "SFViewLoadParams", 
    "SettingsPopover", 
    "SlotLabelElementModel", 
    "SlotLabelHtmlParser", 
    "SlotModel", 
    "SquadActionButtonStateVO", 
    "SquadBonusTooltipContent", 
    "SquadMembersView", 
    "TiersLimitSubview", 
    "Types", 
    "UNDEFINED_ESTIMATED_TIME", 
    "USER_TAG", 
    "VOIP", 
    "ViewImpl", 
    "ViewSettings", 
    "WTRTooltip", 
    "WindowFlags", 
    "WindowStatus", 
    "_LayoutStyle", 
    "_MULTIPLE_FREE_SLOTS_BORDER", 
    "_floatToPercents", 
    "_logger", 
    "_strButtons", 
    "adisp_process", 
    "backport", 
    "channel_num_gen", 
    "createContextMenuData", 
    "dependency", 
    "events", 
    "fillPrestigeEmblemModel", 
    "fillVehicleModel", 
    "formatSearchEstimatedTime", 
    "g_currentVehicle", 
    "g_eventBus", 
    "g_messengerEvents", 
    "getMemberContextMenuData", 
    "getPlatoonBonusState", 
    "hasVehiclePrestige", 
    "i18n", 
    "logging", 
    "prb_getters", 
    "proto_getter"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.AlertTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.AlertTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.AlertTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.AlertTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.AlertTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_Badge__checkLayout", 
    "_Badge__checkType", 
    "_Badge__getIconPath", 
    "_compare", 
    "achievedAt", 
    "badgeID", 
    "data", 
    "getAwardBadgeIcon", 
    "getBadgeClass", 
    "getBadgeIDFromIconPath", 
    "getBadgeVO", 
    "getBigIcon", 
    "getBigIconById", 
    "getDynamicContent", 
    "getHighlightIcon", 
    "getHugeIcon", 
    "getIconPostfix", 
    "getIconX110", 
    "getIconX320", 
    "getLongUserDescription", 
    "getName", 
    "getShortUserName", 
    "getSmallIcon", 
    "getSmallIconById", 
    "getSuffixSmallIcon", 
    "getSuffixSmallIconByID", 
    "getThumbnailIcon", 
    "getUserDescription", 
    "getUserName", 
    "getWeight", 
    "group", 
    "hasDynamicContent", 
    "isAchievable", 
    "isAchieved", 
    "isCollapsible", 
    "isNew", 
    "isObsolete", 
    "isPrefixLayout", 
    "isSelected", 
    "isSuffixLayout", 
    "isTemporary", 
    "isVisibleAsAchievable", 
    "showCongratsView"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge._Badge__checkLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, badgeLayout)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge._Badge__checkType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, badgeType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge._Badge__getIconPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### gui.impl.lobby.platoon.view.platoon_members_view.Badge._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getBadgeClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getBadgeIDFromIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (iconPath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getBadgeVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getBigIconById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, badgeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getDynamicContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getHugeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getIconPostfix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getIconX110

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getIconX320

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getLongUserDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getShortUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getSmallIconById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, badgeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getSuffixSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getSuffixSmallIconByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, badgeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getThumbnailIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getUserDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getWeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.hasDynamicContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.isCollapsible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.isNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.isObsolete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.isPrefixLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.isSuffixLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.isVisibleAsAchievable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.BonusCapsConst

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ADD", 
    "CONFIG_NAME", 
    "OVERRIDE", 
    "REMOVE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.BonusState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "NO_BONUS", 
    "PREM_CREDITS_BONUS", 
    "SQUAD_CREDITS_BONUS", 
    "XP_BONUS"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.CONTEXT_MENU_HANDLER_TYPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.platoon.view.platoon_members_view.CTRL_ENTITY_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "LEGACY", 
    "PREQUEUE", 
    "UNIT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_ChatSubview__addListeners", 
    "_ChatSubview__addMessage", 
    "_ChatSubview__anonymizerController", 
    "_ChatSubview__clearMessages", 
    "_ChatSubview__onAnonymizerStateChanged", 
    "_ChatSubview__onChannelControllerChanged", 
    "_ChatSubview__onInputCleared", 
    "_ChatSubview__onSend", 
    "_ChatSubview__platoonCtrl", 
    "_ChatSubview__removeListeners", 
    "_ChatSubview__updateHeaderText", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "addMessageToView", 
    "onChannelControllerInited", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.platoon_members_view.Configs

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.view.platoon_members_view.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Configs"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.view.platoon_members_view.Enum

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Enum"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Enum"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.EpicMembersView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getWindowInfoTooltipHeaderAndBody", 
    "_prebattleType", 
    "_setNoBonusInformation"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.EpicMembersView._getWindowInfoTooltipHeaderAndBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.EpicMembersView"
}

### gui.impl.lobby.platoon.view.platoon_members_view.EpicMembersView._setNoBonusInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.EpicMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, Vehicles

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CHANNEL_CAROUSEL_ITEM_TYPE_MESSENGER", 
    "CHANNEL_CAROUSEL_ITEM_TYPE_PREBATTLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Social Features and Communication

### gui.impl.lobby.platoon.view.platoon_members_view.MapboxMembersView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addSubviews", 
    "_onFindPlayers", 
    "_prebattleType", 
    "_updateFindPlayersButton"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.MapboxMembersView._addSubviews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MapboxMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.MapboxMembersView._onFindPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MapboxMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.MapboxMembersView._updateFindPlayersButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MapboxMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_MembersWindow__platoonCtrl"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_initialize", 
    "btnFindPlayers", 
    "btnInviteFriends", 
    "btnSwitchReady", 
    "getBtnFindPlayersType", 
    "getBtnInviteFriendsType", 
    "getBtnSwitchReadyType", 
    "getFooterMessage", 
    "getHeaderType", 
    "getIsCommander", 
    "getIsFooterMessageGrey", 
    "getIsHorizontal", 
    "getIsShort", 
    "getPrebattleType", 
    "getShouldShowFindPlayersButton", 
    "getSlots", 
    "getSlotsType", 
    "getWindowTooltipBody", 
    "getWindowTooltipHeader", 
    "header", 
    "onFocusChange", 
    "setFooterMessage", 
    "setIsCommander", 
    "setIsFooterMessageGrey", 
    "setIsHorizontal", 
    "setIsShort", 
    "setPrebattleType", 
    "setShouldShowFindPlayersButton", 
    "setSlots", 
    "setWindowTooltipBody", 
    "setWindowTooltipHeader"
  ], 
  "bases": [
    "gui.impl.gen.view_models.windows.window_model.WindowModel"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.btnFindPlayers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.btnInviteFriends

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

**Additional Topics:** Social Features and Communication

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.btnSwitchReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getBtnFindPlayersType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getBtnInviteFriendsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

**Additional Topics:** Social Features and Communication

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getBtnSwitchReadyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getFooterMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getHeaderType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getIsCommander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getIsFooterMessageGrey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getIsHorizontal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getIsShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getPrebattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getShouldShowFindPlayersButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getWindowTooltipBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getWindowTooltipHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.header

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setFooterMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setIsCommander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setIsFooterMessageGrey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setIsHorizontal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setIsShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setPrebattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setShouldShowFindPlayersButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setWindowTooltipBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setWindowTooltipHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.PLAYER_GUI_STATUS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BATTLE", 
    "CREATOR", 
    "LOCKED", 
    "NORMAL", 
    "READY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.PREBATTLE_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AUTO_INVITE_WINDOW_PY", 
    "BATTLE_SESSION_LIST_WINDOW_PY", 
    "BATTLE_SESSION_ROOM_WINDOW_PY", 
    "EPICBATTLE_LIST_VIEW_PY", 
    "EPIC_TRAINING_ROOM_VIEW_PY", 
    "EPIC_TRAINING_SETTINGS_WINDOW_PY", 
    "FALLOUT_SQUAD_VIEW_PY", 
    "FALLOUT_SQUAD_WINDOW_PY", 
    "PYTHON_ALIASES", 
    "SEND_INVITES_WINDOW_PY", 
    "TRAINING_ADDITIONAL_INFO_COMP7", 
    "TRAINING_LIST_VIEW_PY", 
    "TRAINING_ROOM_VIEW_PY", 
    "TRAINING_SETTINGS_WINDOW_PY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.PROTO_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.PreloadableWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_isPreloading", 
    "_onContentReady", 
    "preload"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.PreloadableWindow._isPreloading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.PreloadableWindow"
}

### gui.impl.lobby.platoon.view.platoon_members_view.PreloadableWindow._onContentReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.PreloadableWindow"
}

### gui.impl.lobby.platoon.view.platoon_members_view.PreloadableWindow.preload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.PreloadableWindow"
}

### gui.impl.lobby.platoon.view.platoon_members_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.view.platoon_members_view.REQUEST_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ACCEPT_SEARCH", 
    "ASSIGN", 
    "AUTO_SEARCH", 
    "BATTLE_QUEUE", 
    "CHANGE_ARENA_GUI", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_FUN_SUB_MODE", 
    "CHANGE_OPENED", 
    "CHANGE_SETTINGS", 
    "CHANGE_UNIT_STATE", 
    "CHANGE_USER_STATUS", 
    "CLOSE_SLOT", 
    "CREATE", 
    "DECLINE_SEARCH", 
    "DEQUEUE", 
    "EPIC_SWAP_BETWEEN_TEAM", 
    "EPIC_SWAP_IN_TEAM", 
    "GET_ROSTER", 
    "GIVE_LEADERSHIP", 
    "JOIN", 
    "KICK", 
    "LEAVE", 
    "LOCK", 
    "MATCHMAKING_INFO", 
    "PREBATTLES_LIST", 
    "QUEUE", 
    "SEND_INVITE", 
    "SET_EQUIPMENT_COMMANDER", 
    "SET_PLAYER_STATE", 
    "SET_RESERVE", 
    "SET_ROSTERS_SLOTS", 
    "SET_SLOT_VEHICLES_FILTER", 
    "SET_SLOT_VEHICLE_TYPE_FILTER", 
    "SET_TEAM_STATE", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "STOP_PLAYERS_MATCHING", 
    "SWAP_TEAMS", 
    "UNASSIGN", 
    "UNITS_LIST", 
    "UNITS_NAV_LEFT", 
    "UNITS_NAV_RIGHT", 
    "UNITS_RECENTER", 
    "UNITS_REFRESH", 
    "UNSET_RESERVE", 
    "UPDATE_STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.platoon.view.platoon_members_view.SettingsPopover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.PopOverViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_members_view.SettingsPopover._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SettingsPopover"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getContent", 
    "getStyleJson", 
    "getType", 
    "setContent", 
    "setStyleJson", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel.getContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel.getStyleJson

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel.setContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel.setStyleJson

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_initialize", 
    "getErrorType", 
    "getEstimatedTime", 
    "getInfoText", 
    "getIsDisabled", 
    "getIsEmpty", 
    "getIsInBattle", 
    "getIsSearching", 
    "getPlayerType", 
    "getPrebattleType", 
    "getSearchStartTime", 
    "getSlotId", 
    "getSlotLabelElements", 
    "getSlotLabelElementsType", 
    "player", 
    "setErrorType", 
    "setEstimatedTime", 
    "setInfoText", 
    "setIsDisabled", 
    "setIsEmpty", 
    "setIsInBattle", 
    "setIsSearching", 
    "setPrebattleType", 
    "setSearchStartTime", 
    "setSlotId", 
    "setSlotLabelElements"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getErrorType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getEstimatedTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getInfoText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getIsEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getIsInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getIsSearching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getPlayerType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getPrebattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getSearchStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getSlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getSlotLabelElements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getSlotLabelElementsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.player

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setErrorType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setEstimatedTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setInfoText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setIsEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setIsInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setIsSearching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setPrebattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setSearchStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setSlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setSlotLabelElements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 78, 
  "attribute_names": [
    "_SquadMembersView__getActionButtonStateVO", 
    "_SquadMembersView__getClientID", 
    "_SquadMembersView__handleSetPrebattleCoolDown", 
    "_SquadMembersView__onAvailableTiersForSearchChanged", 
    "_SquadMembersView__onFocusChange", 
    "_SquadMembersView__onMinimized", 
    "_SquadMembersView__onPlayerSpeaking", 
    "_SquadMembersView__onServerSettingsChange", 
    "_SquadMembersView__onStatusChangedContextMenu", 
    "_SquadMembersView__onUserActionReceived", 
    "_SquadMembersView__onUsersReceived", 
    "_SquadMembersView__setPreBattleCarouselFocus", 
    "_SquadMembersView__setPreBattleCarouselOpened", 
    "_SquadMembersView__updateVoiceChatToggleState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_addSubviewToLayout", 
    "_addSubviews", 
    "_convertSlotLabelData", 
    "_createPremiumBonusModel", 
    "_createXpBonusModel", 
    "_eventsCache", 
    "_finalize", 
    "_getActionButtonStateInfo", 
    "_getEstimatedTimeInQueue", 
    "_getIsVehiclePremium", 
    "_getLayoutStyle", 
    "_getPlatoonSlotsData", 
    "_getTitle", 
    "_getWTRStatus", 
    "_getWindowInfoTooltipHeaderAndBody", 
    "_hasFreeSlot", 
    "_initWindowData", 
    "_initWindowModeSpecificData", 
    "_initialize", 
    "_isCommander", 
    "_itemsCache", 
    "_layoutID", 
    "_lobbyContext", 
    "_onFindPlayers", 
    "_onHidden", 
    "_onInviteFriends", 
    "_onLeavePlatoon", 
    "_onLoading", 
    "_onShown", 
    "_onSwitchReady", 
    "_onToggleMuteAll", 
    "_platoonCtrl", 
    "_prebattleType", 
    "_removeListeners", 
    "_setBonusInformation", 
    "_setHeaderBg", 
    "_setModeSlotSpecificData", 
    "_setNoBonusInformation", 
    "_setPlayerData", 
    "_setVehicleData", 
    "_slotModelClass", 
    "_updateButtons", 
    "_updateFindPlayersButton", 
    "_updateHeader", 
    "_updateMembers", 
    "_updateReadyButton", 
    "_viewModelClass", 
    "bwProto", 
    "createContextMenu", 
    "createPopOverContent", 
    "createToolTipContent", 
    "getPrbEntityType", 
    "getPrebattleType", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__getActionButtonStateVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__getClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__handleSetPrebattleCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onAvailableTiersForSearchChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onFocusChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onMinimized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onPlayerSpeaking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID, isSpeak)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onStatusChangedContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, windowStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, user, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onUsersReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFocusIn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isWindowOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__updateVoiceChatToggleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addSubviewToLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subview)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addSubviews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._convertSlotLabelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slotLabelArray, slotLabelHtml)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._createPremiumBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._createXpBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getActionButtonStateInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getEstimatedTimeInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getIsVehiclePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getLayoutStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getWTRStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getWindowInfoTooltipHeaderAndBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initWindowData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initWindowModeSpecificData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._isCommander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onFindPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onInviteFriends

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onLeavePlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onSwitchReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onToggleMuteAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setBonusInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setHeaderBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fileName, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setModeSlotSpecificData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotData, slotModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setNoBonusInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setPlayerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accID, isWTREnabled, slotData, playerData, slotModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotData, slotModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._slotModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateFindPlayersButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateReadyButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._viewModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.getPrebattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_TiersLimitSubview__addListeners", 
    "_TiersLimitSubview__lobbyContext", 
    "_TiersLimitSubview__onMembersUpdate", 
    "_TiersLimitSubview__onReset", 
    "_TiersLimitSubview__onServerSettingsChange", 
    "_TiersLimitSubview__onSettingsChanged", 
    "_TiersLimitSubview__onShow", 
    "_TiersLimitSubview__platoonCtrl", 
    "_TiersLimitSubview__removeListeners", 
    "_TiersLimitSubview__settingsCore", 
    "_TiersLimitSubview__updateSettingsButtonIsPressedState", 
    "_TiersLimitSubview__updateTierFilterString", 
    "_TiersLimitSubview__updateViewModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "createToolTipContent", 
    "hideSettings", 
    "resetState", 
    "setShowCallback", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__onMembersUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__onReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__onShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__updateSettingsButtonIsPressedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__updateTierFilterString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview.hideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview.resetState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview.setShowCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.UNDEFINED_ESTIMATED_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "BAN_CHAT", 
    "CACHED", 
    "CLAN_MEMBER", 
    "CURRENT", 
    "FRIEND", 
    "IGNORED", 
    "IGNORED_TMP", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "INVALID_NAME", 
    "INVALID_RATING", 
    "MUTED", 
    "OTHER_CLAN_MEMBER", 
    "PRESENCE_DND", 
    "SEARCH", 
    "SUB_APPROVED", 
    "SUB_CANCELED", 
    "SUB_FROM", 
    "SUB_IN_PROCESS", 
    "SUB_NONE", 
    "SUB_PENDING_IN", 
    "SUB_PENDING_OUT", 
    "SUB_TO", 
    "TEMP", 
    "WO_NOTIFICATION", 
    "_ALL_CONTACTS", 
    "_CLOSED_CONTACTS", 
    "_SHARED_TAGS", 
    "filterAllContactsTags", 
    "filterClosedContactsTags", 
    "filterSharedTags", 
    "filterToRemoveTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl"
}

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl"
}

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_members_view.WindowFlags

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

### gui.impl.lobby.platoon.view.platoon_members_view.WindowStatus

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

### gui.impl.lobby.platoon.view.platoon_members_view._LayoutStyle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "HORIZONTAL", 
    "HORIZONTAL_SHORT", 
    "VERTICAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view._LayoutStyle._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view._LayoutStyle"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_members_view._logger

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

### gui.impl.lobby.platoon.view.platoon_members_view._strButtons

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.view.platoon_members_view.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.platoon.view.platoon_members_view.createContextMenuData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_members_view.fillVehicleModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.platoon.view.platoon_members_view.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.platoon.view.platoon_members_view.getPlatoonBonusState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.impl.lobby.platoon.view.platoon_members_view.PLAYER_GUI_STATUS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.EpicMembersView - **INHERITS** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.EpicMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.EpicMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.EpicMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.EpicMembersView._setNoBonusInformation (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.CONTEXT_MENU_HANDLER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_members_view.SettingsPopover - **INHERITS** -> gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.SettingsPopover - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SettingsPopover._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.fightClick (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getQuests (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getModeState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isActive (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getStats (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__updateViewModel (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__onMembersUpdate (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__onSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview.setShowCallback (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview.hideSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview.resetState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__updateSettingsButtonIsPressedState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__onShow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__onReset (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__updateTierFilterString (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.WindowStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG.filterSharedTags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addSubviewToLayout (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getEstimatedTimeInQueue (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getWTRStatus (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getLayoutStyle (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setNoBonusInformation (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onUserActionReceived (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onHidden (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateHeader (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onShown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateReadyButton (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onFocusChange (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__handleSetPrebattleCoolDown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setPlayerData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initWindowData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._createXpBonusModel (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initWindowModeSpecificData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setModeSlotSpecificData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onLeavePlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._convertSlotLabelData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._viewModelClass (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._isCommander (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getTitle (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onUsersReceived (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__updateVoiceChatToggleState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselOpened (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onInviteFriends (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onSwitchReady (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onMinimized (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselFocus (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onFindPlayers (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setBonusInformation (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onStatusChangedContextMenu (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getActionButtonStateInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__getActionButtonStateVO (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onToggleMuteAll (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._slotModelClass (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setVehicleData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateFindPlayersButton (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateButtons (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onPlayerSpeaking (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onAvailableTiersForSearchChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateMembers (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.getPrebattleType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addSubviews (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setHeaderBg (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getIsVehiclePremium (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__getClientID (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._createPremiumBonusModel (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindow - **INHERITS** -> gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_members_view.PreloadableWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.PreloadableWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.PreloadableWindow.preload (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.PreloadableWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.PreloadableWindow._isPreloading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.PreloadableWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.PreloadableWindow._onContentReady (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.getThumbnailIcon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.getBadgeVO (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.isNew (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.getBigIcon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.isPrefixLayout (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge._Badge__checkLayout (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.getSmallIconById (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.isObsolete (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.getUserDescription (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.getIconPostfix (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.getWeight (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.isSuffixLayout (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.getName (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.hasDynamicContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.getAwardBadgeIcon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge._Badge__checkType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.getSmallIcon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge._Badge__getIconPath (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.getLongUserDescription (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.getBadgeIDFromIconPath (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.getSuffixSmallIconByID (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.getUserName (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.getHighlightIcon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge._compare (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.getHugeIcon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.isCollapsible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.getSuffixSmallIcon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.getShortUserName (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.isVisibleAsAchievable (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.getIconX320 (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.getBigIconById (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.getIconX110 (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.getBadgeClass (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Badge.getDynamicContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setSearchStartTime (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setIsSearching (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getInfoText (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getSlotLabelElements (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setIsInBattle (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setInfoText (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getSearchStartTime (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getEstimatedTime (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.player (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getPrebattleType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setEstimatedTime (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setErrorType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setIsEmpty (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setPrebattleType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setSlotId (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setSlotLabelElements (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotModel._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getIsInBattle (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setIsDisabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getIsSearching (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getSlotId (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getErrorType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getIsEmpty (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getPlayerType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getSlotLabelElementsType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.Enum - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Enum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Enum - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Enum._convert (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BonusState - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.CTRL_ENTITY_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.BonusCapsConst - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel.getType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel.setStyleJson (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel.getContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel.getStyleJson (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel.setContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel.setType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.platoon.view.platoon_members_view.REQUEST_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_members_view - **IMPORTS** -> VOIP (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.Configs - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Configs._member_type_ (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **INHERITS** -> gui.impl.gen.view_models.windows.window_model.WindowModel (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getIsCommander (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getWindowTooltipBody (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setFooterMessage (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setIsCommander (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.header (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getFooterMessage (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setIsShort (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getBtnInviteFriendsType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.btnInviteFriends (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.btnSwitchReady (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setIsFooterMessageGrey (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getIsFooterMessageGrey (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.btnFindPlayers (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getIsShort (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setWindowTooltipBody (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getIsHorizontal (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setWindowTooltipHeader (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setShouldShowFindPlayersButton (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setPrebattleType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getHeaderType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setIsHorizontal (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getWindowTooltipHeader (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getBtnFindPlayersType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getBtnSwitchReadyType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getShouldShowFindPlayersButton (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getPrebattleType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_members_view.PREBATTLE_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view._LayoutStyle - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view._LayoutStyle - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view._LayoutStyle._member_type_ (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view - **IMPORTS** -> messenger.ext.channel_num_gen (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_members_view.AlertTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.AlertTooltip - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.AlertTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.AlertTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.AlertTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.MapboxMembersView - **INHERITS** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.MapboxMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MapboxMembersView._addSubviews (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MapboxMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MapboxMembersView._updateFindPlayersButton (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MapboxMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.MapboxMembersView._onFindPlayers (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **INHERITS** -> messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onSend (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__clearMessages (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onAnonymizerStateChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__updateHeaderText (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onChannelControllerChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__addMessage (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview.onChannelControllerInited (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview.addMessageToView (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onInputCleared (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.EventMembersView - **INHERITS** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.EventMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.EventMembersView._addSubviews (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.EventMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.EventMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.EventMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.EventMembersView._onFindPlayers (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.EventMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.EventMembersView._setNoBonusInformation (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BonusModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.BonusModel.getAmount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.BonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.BonusModel.getCurrency (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.BonusModel.setCurrency (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BonusModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.BonusModel.setAmount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer.destroy (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_members_view.BackportContextMenuWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.BackportContextMenuWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.BackportContextMenuWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BackportContextMenuWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BackportContextMenuWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.BackportContextMenuWindow._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.PremiumConfigs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.WTRTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.WTRTooltip - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.WTRTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.WTRTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.WTRTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.ChannelCarouselEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.PrebattleTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.PrebattleTypes - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.PrebattleTypes._member_type_ (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Types - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.Types - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.Types._member_type_ (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView - **INHERITS** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView._addSubviews (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView._setHeaderBg (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView._BattleRoyaleMembersView__sortCurrentUser (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView._getIsVehiclePremium (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView._getWTRStatus (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView._onFindPlayers (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView._getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO - **INHERITS** -> gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.ActionButtonStateVO (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO._getLabel (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO._isEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO._getIdleStateStr (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO._getReadyValidInSlotStateStr (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO._getArenaStateStr (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser - **INHERITS** -> HTMLParser.HTMLParser (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser._SlotLabelHtmlParser__attrsToDict (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser.handle_starttag (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser.getElements (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser.handle_data (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.proto_getter - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_members_view.proto_getter.get (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_members_view.SFViewLoadParams.uiImpl (Runtime property descriptor)