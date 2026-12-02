# gui.shared.system_factory

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.shared.system_factory
- **Objects:** 350
- **Updated:** 2026-12-02 11:17:10

## Objects

### gui.shared.system_factory

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/system_factory.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 353, 
  "attribute_names": [
    "ADVANCED_CHAT_COMPONENT", 
    "AMMUNITION_PANEL_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "ARENA_DESCRIPTION", 
    "ARENA_SQUAD_FINDER", 
    "AWARD_CONTROLLER_HANDLERS", 
    "BANNER_ENTRY_POINT_LUI_RULE", 
    "BANNER_ENTRY_POINT_VALIDATOR", 
    "BATTLE_BUTTON_MANUAL_CONTROL", 
    "BATTLE_CHANEL_CONTROLLER", 
    "BATTLE_ENTRY", 
    "BATTLE_QUEUE_PROVIDER", 
    "BATTLE_REPO", 
    "BATTLE_RESULTS_STATS_SORTING", 
    "BATTLE_RESULT_PROGRESS_PRESENTER", 
    "BATTLE_RESULT_STATS_CONTROLLER", 
    "BATTLE_TIPS_CRITERIA", 
    "BATTLE_TOOLTIP_BUILDERS", 
    "BONUS_PACKER", 
    "BONUS_TOKENS", 
    "BONUS_TYPE_MODE_NAME_KWARGS", 
    "C11N_MESSAGE_LOCK_ALIASES", 
    "CAN_SELECT_PRB_ENTITY", 
    "CAROUSEL_EVENTS_ENTRIES", 
    "CLASS_TAG_GETTER", 
    "CONTEXT_MENU_COMMANDS", 
    "CONTEXT_MENU_OPTION_BUILDER", 
    "CREDITS_STATISTICS_PACKER", 
    "CUSTOMIZATION_HANGAR_AVAILABLE", 
    "CollectEventsManager", 
    "DYNAMIC_BATTLE_REPO", 
    "DYNAMIC_LOBBY_HEADER_TYPES", 
    "DYNAMIC_RANDOM_HANGAR_PRESENTERS", 
    "DYNAMIC_UMG_INFO_PAGE_PRESENTERS", 
    "DYNAMIC_UMG_INTRO_PRESENTERS", 
    "DYNAMIC_UMG_WINBACK_PRESENTERS", 
    "DYNAMIC_VIEWS_FOR_MONITORING", 
    "DYN_OBJ_CACHE", 
    "EARNED_XP_DETAILS_PACKER", 
    "EQUIPMENT_ITEMS", 
    "EQUIPMENT_TRIGGERS", 
    "FREE_XP_DETAILS_PACKER", 
    "GAMEFACE_NOTIFICATIONS", 
    "GAME_CONTROLLERS", 
    "GAME_MODE_ARENA_INFO_KEYS", 
    "GUI_ITEMS_CACHE_INVALIDATOR", 
    "GuiItemsCacheInvalidatorParams", 
    "HANGAR_DYNAMIC_GUI_PROVIDERS", 
    "HANGAR_MENU_ITEMS", 
    "HANGAR_PRESETS_READERS", 
    "HIT_DIRECTION_CONTROLLER", 
    "IGNORED_MODE_FOR_AUTO_SELECTED_VEHICLE", 
    "INGAME_HELP_PAGES_BUILDERS", 
    "LIFECYCLE_HANDLED_SUB_VIEWS", 
    "LIMITED_UI_TOKENS", 
    "LOBBY_HEADER_TAB", 
    "LOBBY_TOOLTIP_BUILDERS", 
    "LOOTBOX_AUTOOPEN_SUBFORMATTERS", 
    "LOOTBOX_INFO_PAGE", 
    "LOOTBOX_MAIN_VIEW", 
    "LOOTBOX_SYSTEM_FORMATTER", 
    "LOW_PRIORITY_WULF_WINDOWS", 
    "MESSENGER_CLIENT_FORMATTERS", 
    "MESSENGER_SERVER_FORMATTERS", 
    "MODE_HIDDEN_VEHICLES_CRITERIA", 
    "MODE_SELECTOR_ITEM", 
    "MODE_SELECTOR_TOOLTIP", 
    "NOTIFICATIONS_ACTIONS_HANDLERS", 
    "NOTIFICATIONS_LISTENERS", 
    "OPTIMIZED_VIEWS", 
    "OrderedDict", 
    "PBR_STORAGE", 
    "PBS_ENTRY_STATE", 
    "PET_SYSTEM_PROMO_INFO", 
    "POSTBATTLE_SQUAD_FINDER", 
    "POSTMORTEM_INFO_VIEW", 
    "PRB_CONDITION_ICON", 
    "PRB_INVITE_HTML_FORMATTER", 
    "PRB_MODE_NAME_KWARGS", 
    "PREBATTLE_CONTROL_MODE", 
    "PREBATTLE_HIGHLIGHTS_WINDOW", 
    "ProxyInjection", 
    "QUESTS_GROUP_SORT_FUNC", 
    "QUEST_BUILDERS", 
    "QUEST_FLAGS", 
    "QUEUE", 
    "QUEUE_ENTRY_POINT", 
    "QUEUE_MODE_NAME_KWARGS", 
    "REPLAY_MODE_TAG", 
    "REPLAY_RECORD_MAP", 
    "SCALEFORM_BATTLE_PACKAGES", 
    "SCALEFORM_COMMON_PACKAGES", 
    "SCALEFORM_LOBBY_PACKAGES", 
    "SEASON_PROVIDER_HANDLER", 
    "SENIORITY_AWARDS_BANNER_CLASS", 
    "SENIORITY_AWARDS_EXTRA_REWARDS", 
    "SENIORITY_AWARD_VIEW_CLASS", 
    "SENIORITY_VEHICLE_VIEW_CLASS", 
    "SHARED_REPO", 
    "SPECIAL_QUESTS_CHECKERS", 
    "TEAM_VOIP_SUPPORT", 
    "TOKEN_QUEST_SUBFORMATTERS", 
    "TOKEN_STYLE_RESOURCES", 
    "TRAINING_ROOM_EXTERNAL_HANDLERS", 
    "UNIT_ENTITY", 
    "UNIT_ENTITY_BY_TYPE", 
    "UNIT_ENTRY_POINT", 
    "UNIT_ENTRY_POINT_BY_TYPE", 
    "UNIT_MEMBERS_ORDER_KEY", 
    "USER_MISSION_PLUGIN", 
    "VEHICLE_READY_CHECKERS", 
    "VEHICLE_VIEW_STATE", 
    "VIEWS_FOR_MONITORING", 
    "absolute_import", 
    "collectAdvancedChatComponent", 
    "collectAllNotificationsActionsHandlers", 
    "collectAllNotificationsListeners", 
    "collectAllStorages", 
    "collectAmmunitionPanelView", 
    "collectAmmunitionSetupView", 
    "collectArenaDescrs", 
    "collectAwardControllerHandlers", 
    "collectBannerEntryPointValidator", 
    "collectBattleButtonManualControl", 
    "collectBattleChanelController", 
    "collectBattleControllerRepo", 
    "collectBattleEntry", 
    "collectBattleQueueProvider", 
    "collectBattleResultStatsCtrl", 
    "collectBattleResultsEntryState", 
    "collectBattleResultsStatsSorting", 
    "collectBattleTipsCriteria", 
    "collectBattleTooltipsBuilders", 
    "collectBonusPackers", 
    "collectBonusTokens", 
    "collectC11nMessageLockAliases", 
    "collectCanSelectPrbEntity", 
    "collectCarouselEventEntryPoints", 
    "collectCreditsStatisticsPacker", 
    "collectCustomizationHangarDecorator", 
    "collectDisplayedClassTagGetter", 
    "collectDynObjCache", 
    "collectDynamicBattleControllerRepo", 
    "collectDynamicLobbyHeaderTypes", 
    "collectDynamicPetPromoInfoPresenters", 
    "collectDynamicRandomHangarPresenters", 
    "collectDynamicUmgInfoPagePresenters", 
    "collectDynamicUmgIntroPresenters", 
    "collectDynamicUmgWinbackPresenters", 
    "collectDynamicViewsForMonitoring", 
    "collectEarnedXpDetailsPacker", 
    "collectEntryPoint", 
    "collectEquipmentItem", 
    "collectEquipmentTrigger", 
    "collectFreeXpDetailsPacker", 
    "collectGameControllers", 
    "collectGameModeArenaInfoKeys", 
    "collectGamefaceNotifications", 
    "collectGuiItemsCacheInvalidators", 
    "collectHangarDynamicGuiProviders", 
    "collectHangarPresetsReaders", 
    "collectHitDirectionController", 
    "collectIgnoredModeForAutoSelectVehicle", 
    "collectIngameHelpPagesBuilders", 
    "collectLegacyEntity", 
    "collectLegacyEntryPoint", 
    "collectLegacyEntryPointByType", 
    "collectLifecycleHandledSubViews", 
    "collectLimitedUITokens", 
    "collectLobbyContexMenuHandler", 
    "collectLobbyContexMenuOptionBuilders", 
    "collectLobbyHeaderTabs", 
    "collectLobbyTooltipsBuilders", 
    "collectLootBoxAutoOpenSubFormatters", 
    "collectLootBoxInfoPage", 
    "collectLootBoxMainView", 
    "collectLootBoxSystemFormatter", 
    "collectLowPriorityWindows", 
    "collectMenuItems", 
    "collectMessengerClientFormatter", 
    "collectMessengerServerFormatter", 
    "collectModeHiddenVehiclesCriteria", 
    "collectModeNameKwargsByBonusType", 
    "collectModeNameKwargsByPrbType", 
    "collectModeNameKwargsByQueueType", 
    "collectModeSelectorItem", 
    "collectModeSelectorTooltips", 
    "collectOptimizedViews", 
    "collectPostbattleSquadFinder", 
    "collectPostmortemInfoView", 
    "collectPrbInviteHtmlFormatter", 
    "collectPrbStorage", 
    "collectPrebattleConditionIcon", 
    "collectPrebattleCtrlMode", 
    "collectPrebattleHighlightsWindow", 
    "collectProgressionPresenters", 
    "collectQuestBuilders", 
    "collectQuestFlags", 
    "collectQuestsGroupSortingFuncs", 
    "collectQueueEntity", 
    "collectReadyVehicleChekers", 
    "collectReplayModeTag", 
    "collectReplayRecordMap", 
    "collectScaleformBattlePackages", 
    "collectScaleformLobbyPackages", 
    "collectSeasonProviderHandler", 
    "collectSeniorityAwardViewClass", 
    "collectSeniorityAwardsBannerClass", 
    "collectSeniorityAwardsExtraRewards", 
    "collectSeniorityVehicleViewClass", 
    "collectSharedControllerRepo", 
    "collectSpecialQuestsCheckers", 
    "collectSquadFinder", 
    "collectTeamVoipSupport", 
    "collectTokenQuestsSubFormatters", 
    "collectTokenStyleResources", 
    "collectTrainingRoomExternalHandlers", 
    "collectUnitEntity", 
    "collectUnitEntryPoint", 
    "collectUnitEntryPointByType", 
    "collectUnitMembersOrderKey", 
    "collectUserMissionPlugins", 
    "collectVehicleViewStates", 
    "collectViewsForMonitoring", 
    "defaultdict", 
    "namedtuple", 
    "registerAdvancedChatComponent", 
    "registerAmmunitionPanelView", 
    "registerAmmunitionSetupView", 
    "registerArenaDescrs", 
    "registerAwardControllerHandler", 
    "registerAwardControllerHandlers", 
    "registerBannerEntryPointLUIRule", 
    "registerBannerEntryPointValidator", 
    "registerBattleButtonManualControl", 
    "registerBattleChanelController", 
    "registerBattleControllerRepo", 
    "registerBattleEntry", 
    "registerBattleQueueProvider", 
    "registerBattleResultStatsCtrl", 
    "registerBattleResultsEntryState", 
    "registerBattleResultsStatsSorting", 
    "registerBattleTipCriteria", 
    "registerBattleTipsCriteria", 
    "registerBattleTooltipsBuilders", 
    "registerBonusPackers", 
    "registerBonusTokens", 
    "registerC11nMessageLockAliases", 
    "registerCanSelectPrbEntity", 
    "registerCarouselEventEntryPoint", 
    "registerCreditsStatisticsPacker", 
    "registerCustomizationHangarDecorator", 
    "registerDisplayedClassTagGetter", 
    "registerDynObjCache", 
    "registerDynamicBattleControllerRepo", 
    "registerDynamicLobbyHeaderTypes", 
    "registerDynamicPetPromoInfoPresenters", 
    "registerDynamicRandomHangarPresenters", 
    "registerDynamicUmgInfoPagePresenters", 
    "registerDynamicUmgIntroPresenters", 
    "registerDynamicUmgWinbackPresenters", 
    "registerDynamicViewsForMonitoring", 
    "registerEarnedXpDetailsPacker", 
    "registerEntryPoint", 
    "registerEquipmentItem", 
    "registerEquipmentTrigger", 
    "registerFreeXpDetailsPacker", 
    "registerGameControllers", 
    "registerGameModeArenaInfoKeys", 
    "registerGamefaceNotifications", 
    "registerGuiItemsCacheInvalidators", 
    "registerHangarDynamicGuiProvider", 
    "registerHangarPresetsReader", 
    "registerHitDirectionController", 
    "registerIgnoredModeForAutoSelectVehicle", 
    "registerIngameHelpPagesBuilder", 
    "registerIngameHelpPagesBuilders", 
    "registerLegacyEntity", 
    "registerLegacyEntryPoint", 
    "registerLegacyEntryPointByType", 
    "registerLifecycleHandledSubViews", 
    "registerLimitedUIToken", 
    "registerLimitedUITokens", 
    "registerLobbyContexMenuHandler", 
    "registerLobbyContexMenuOptionBuilder", 
    "registerLobbyHeaderTab", 
    "registerLobbyTooltipsBuilders", 
    "registerLootBoxAutoOpenSubFormatter", 
    "registerLootBoxAutoOpenSubFormatters", 
    "registerLootBoxInfoPage", 
    "registerLootBoxMainView", 
    "registerLootBoxSystemFormatter", 
    "registerLowPriorityWulfWindows", 
    "registerMenuItems", 
    "registerMessengerClientFormatter", 
    "registerMessengerServerFormatter", 
    "registerModeHiddenVehiclesCriteria", 
    "registerModeNameKwargsGetterByBonusType", 
    "registerModeNameKwargsGetterByPrb", 
    "registerModeNameKwargsGetterByQueue"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.ADVANCED_CHAT_COMPONENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.shared.system_factory.AMMUNITION_PANEL_VIEW

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

44

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.shared.system_factory.AMMUNITION_SETUP_VIEW

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

65

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.ARENA_DESCRIPTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

26

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.ARENA_SQUAD_FINDER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

27

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.AWARD_CONTROLLER_HANDLERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

30

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.shared.system_factory.BANNER_ENTRY_POINT_LUI_RULE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

36

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.BANNER_ENTRY_POINT_VALIDATOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

23

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.BATTLE_BUTTON_MANUAL_CONTROL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

72

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.BATTLE_CHANEL_CONTROLLER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

51

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.BATTLE_ENTRY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

76

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.BATTLE_QUEUE_PROVIDER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

24

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking, Platform and System Integration

### gui.shared.system_factory.BATTLE_REPO

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.BATTLE_RESULTS_STATS_SORTING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

57

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.BATTLE_RESULT_PROGRESS_PRESENTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

75

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.BATTLE_RESULT_STATS_CONTROLLER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

32

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.BATTLE_TIPS_CRITERIA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

25

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.BATTLE_TOOLTIP_BUILDERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.BONUS_PACKER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

91

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.BONUS_TOKENS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

69

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.BONUS_TYPE_MODE_NAME_KWARGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

40

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.C11N_MESSAGE_LOCK_ALIASES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

93

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.CAN_SELECT_PRB_ENTITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

31

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.CAROUSEL_EVENTS_ENTRIES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

35

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Platform and System Integration

### gui.shared.system_factory.CLASS_TAG_GETTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

74

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.CONTEXT_MENU_COMMANDS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

48

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.shared.system_factory.CONTEXT_MENU_OPTION_BUILDER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

49

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.shared.system_factory.CREDITS_STATISTICS_PACKER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

90

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.shared.system_factory.CUSTOMIZATION_HANGAR_AVAILABLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

53

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.CollectEventsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "addListener", 
    "handleEvent", 
    "handlers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.shared.system_factory.CollectEventsManager.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.system_factory.CollectEventsManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.CollectEventsManager.handleEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.system_factory.CollectEventsManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.shared.system_factory.CollectEventsManager.handlers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.system_factory.CollectEventsManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.DYNAMIC_BATTLE_REPO

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

87

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.DYNAMIC_LOBBY_HEADER_TYPES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

92

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.DYNAMIC_RANDOM_HANGAR_PRESENTERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

85

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.shared.system_factory.DYNAMIC_UMG_INFO_PAGE_PRESENTERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

96

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.DYNAMIC_UMG_INTRO_PRESENTERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

94

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.DYNAMIC_UMG_WINBACK_PRESENTERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

95

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.DYNAMIC_VIEWS_FOR_MONITORING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

77

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.DYN_OBJ_CACHE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

46

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.EARNED_XP_DETAILS_PACKER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

88

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.EQUIPMENT_ITEMS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.EQUIPMENT_TRIGGERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

59

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.FREE_XP_DETAILS_PACKER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

89

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.GAMEFACE_NOTIFICATIONS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

63

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.shared.system_factory.GAME_CONTROLLERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.GAME_MODE_ARENA_INFO_KEYS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

64

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.GUI_ITEMS_CACHE_INVALIDATOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

66

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.GuiItemsCacheInvalidatorParams

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

GuiItemsCacheInvalidatorParams(inventory, invalidate, diff)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "diff", 
    "invalidate", 
    "inventory"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Security and Validation

### gui.shared.system_factory.GuiItemsCacheInvalidatorParams._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.system_factory.GuiItemsCacheInvalidatorParams"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.GuiItemsCacheInvalidatorParams._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GuiItemsCacheInvalidatorParams object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.system_factory.GuiItemsCacheInvalidatorParams"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.GuiItemsCacheInvalidatorParams._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GuiItemsCacheInvalidatorParams object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.system_factory.GuiItemsCacheInvalidatorParams"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.GuiItemsCacheInvalidatorParams.diff

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.system_factory.GuiItemsCacheInvalidatorParams"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.GuiItemsCacheInvalidatorParams.invalidate

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.system_factory.GuiItemsCacheInvalidatorParams"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Security and Validation

### gui.shared.system_factory.GuiItemsCacheInvalidatorParams.inventory

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.system_factory.GuiItemsCacheInvalidatorParams"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.HANGAR_DYNAMIC_GUI_PROVIDERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

43

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.shared.system_factory.HANGAR_PRESETS_READERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

42

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.shared.system_factory.HIT_DIRECTION_CONTROLLER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

52

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.IGNORED_MODE_FOR_AUTO_SELECTED_VEHICLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

67

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Vehicles

### gui.shared.system_factory.INGAME_HELP_PAGES_BUILDERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

28

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.LIFECYCLE_HANDLED_SUB_VIEWS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

71

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.LIMITED_UI_TOKENS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

37

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.LOBBY_HEADER_TAB

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

62

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.LOBBY_TOOLTIP_BUILDERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.LOOTBOX_AUTOOPEN_SUBFORMATTERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

58

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.LOOTBOX_INFO_PAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

97

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.LOOTBOX_MAIN_VIEW

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

98

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.LOOTBOX_SYSTEM_FORMATTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

105

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.LOW_PRIORITY_WULF_WINDOWS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables

### gui.shared.system_factory.MESSENGER_CLIENT_FORMATTERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

19

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.shared.system_factory.MESSENGER_SERVER_FORMATTERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

34

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.shared.system_factory.MODE_HIDDEN_VEHICLES_CRITERIA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

81

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Vehicles

### gui.shared.system_factory.MODE_SELECTOR_ITEM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

21

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.MODE_SELECTOR_TOOLTIP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

22

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.NOTIFICATIONS_ACTIONS_HANDLERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

18

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Social Features and Communication

### gui.shared.system_factory.NOTIFICATIONS_LISTENERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

17

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Social Features and Communication

### gui.shared.system_factory.OPTIMIZED_VIEWS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

54

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.system_factory.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.system_factory.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.system_factory.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.system_factory.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.system_factory.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.system_factory.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.system_factory.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.system_factory.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.system_factory.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.system_factory.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.system_factory.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.system_factory.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.system_factory.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.system_factory.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.PBR_STORAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

15

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.PBS_ENTRY_STATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

82

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.PET_SYSTEM_PROMO_INFO

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

102

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.POSTBATTLE_SQUAD_FINDER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

79

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.PRB_CONDITION_ICON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

41

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.PRB_INVITE_HTML_FORMATTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

16

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.shared.system_factory.PRB_MODE_NAME_KWARGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

38

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.PREBATTLE_CONTROL_MODE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

73

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.PREBATTLE_HIGHLIGHTS_WINDOW

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

101

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.ProxyInjection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.QUESTS_GROUP_SORT_FUNC

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

103

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.shared.system_factory.QUEST_BUILDERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

29

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.shared.system_factory.QUEST_FLAGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

56

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.shared.system_factory.QUEUE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

9

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking, Platform and System Integration

### gui.shared.system_factory.QUEUE_ENTRY_POINT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking, Platform and System Integration

### gui.shared.system_factory.REPLAY_MODE_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

55

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Replays and Battle Recording

### gui.shared.system_factory.REPLAY_RECORD_MAP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

99

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Replays and Battle Recording

### gui.shared.system_factory.SCALEFORM_BATTLE_PACKAGES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Platform and System Integration

### gui.shared.system_factory.SCALEFORM_COMMON_PACKAGES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Platform and System Integration, Resources and Configuration

### gui.shared.system_factory.SCALEFORM_LOBBY_PACKAGES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Platform and System Integration, Resources and Configuration

### gui.shared.system_factory.SEASON_PROVIDER_HANDLER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

33

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.shared.system_factory.SENIORITY_AWARDS_BANNER_CLASS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

109

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.SENIORITY_AWARDS_EXTRA_REWARDS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

106

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.shared.system_factory.SENIORITY_AWARD_VIEW_CLASS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

107

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.SENIORITY_VEHICLE_VIEW_CLASS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

108

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### gui.shared.system_factory.SHARED_REPO

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

47

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.SPECIAL_QUESTS_CHECKERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.shared.system_factory.TEAM_VOIP_SUPPORT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

84

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.TOKEN_QUEST_SUBFORMATTERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

20

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.shared.system_factory.TOKEN_STYLE_RESOURCES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

104

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.UNIT_ENTITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.UNIT_ENTITY_BY_TYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

13

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.UNIT_ENTRY_POINT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

12

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.UNIT_ENTRY_POINT_BY_TYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

14

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.UNIT_MEMBERS_ORDER_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

83

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.USER_MISSION_PLUGIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.shared.system_factory.VEHICLE_READY_CHECKERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

78

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### gui.shared.system_factory.VEHICLE_VIEW_STATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

45

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### gui.shared.system_factory.VIEWS_FOR_MONITORING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

70

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectAdvancedChatComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.shared.system_factory.collectAllNotificationsActionsHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Social Features and Communication

### gui.shared.system_factory.collectAllNotificationsListeners

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Social Features and Communication

### gui.shared.system_factory.collectAllStorages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectAmmunitionPanelView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewAlias)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.shared.system_factory.collectAmmunitionSetupView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewAlias)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectArenaDescrs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectAwardControllerHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.shared.system_factory.collectBannerEntryPointValidator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (alias)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectBattleButtonManualControl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectBattleControllerRepo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, setup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectBattleEntry

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaGuiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectBattleQueueProvider

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking, Platform and System Integration

### gui.shared.system_factory.collectBattleResultsEntryState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectBattleTipsCriteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectBattleTooltipsBuilders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectBonusPackers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectBonusTokens

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectC11nMessageLockAliases

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectCanSelectPrbEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectCarouselEventEntryPoints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Platform and System Integration

### gui.shared.system_factory.collectCreditsStatisticsPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.shared.system_factory.collectCustomizationHangarDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectDisplayedClassTagGetter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectDynObjCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaGuiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectDynamicBattleControllerRepo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (setup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectDynamicLobbyHeaderTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectDynamicPetPromoInfoPresenters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectDynamicRandomHangarPresenters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.shared.system_factory.collectDynamicUmgInfoPagePresenters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectDynamicUmgIntroPresenters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectDynamicUmgWinbackPresenters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectDynamicViewsForMonitoring

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectEarnedXpDetailsPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectEntryPoint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectEquipmentItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (equipmentName, isReplay, args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectEquipmentTrigger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (equipmentName, isReplay)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectFreeXpDetailsPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectGameModeArenaInfoKeys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectGuiItemsCacheInvalidators

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectHangarDynamicGuiProviders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (config)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.shared.system_factory.collectHangarPresetsReaders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.shared.system_factory.collectHitDirectionController

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, defaultHitDirectionType, defaultHitDirectionPlayerType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectIgnoredModeForAutoSelectVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Vehicles

### gui.shared.system_factory.collectIngameHelpPagesBuilders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectLegacyEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pbrType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectLegacyEntryPoint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectLegacyEntryPointByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pbrType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectLifecycleHandledSubViews

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectLimitedUITokens

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectLobbyContexMenuHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (optionID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.shared.system_factory.collectLobbyContexMenuOptionBuilders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectLobbyHeaderTabs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectLobbyTooltipsBuilders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectLootBoxAutoOpenSubFormatters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectLootBoxMainView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectLowPriorityWindows

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables

### gui.shared.system_factory.collectMenuItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (hangarMode)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectMessengerClientFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msgType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.shared.system_factory.collectMessengerServerFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msgType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.shared.system_factory.collectModeHiddenVehiclesCriteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Vehicles

### gui.shared.system_factory.collectModeNameKwargsByBonusType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectModeNameKwargsByPrbType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectModeNameKwargsByQueueType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking, Platform and System Integration

### gui.shared.system_factory.collectModeSelectorItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbActionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectModeSelectorTooltips

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectPostbattleSquadFinder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectPostmortemInfoView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectPrbInviteHtmlFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.shared.system_factory.collectPrbStorage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectPrebattleConditionIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectPrebattleCtrlMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectPrebattleHighlightsWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectProgressionPresenters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.shared.system_factory.collectQuestBuilders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.shared.system_factory.collectQuestFlags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.shared.system_factory.collectQuestsGroupSortingFuncs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.shared.system_factory.collectQueueEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.shared.system_factory.collectReadyVehicleChekers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### gui.shared.system_factory.collectReplayModeTag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Replays and Battle Recording

### gui.shared.system_factory.collectReplayRecordMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Replays and Battle Recording

### gui.shared.system_factory.collectScaleformBattlePackages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Platform and System Integration

### gui.shared.system_factory.collectScaleformLobbyPackages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Platform and System Integration, Resources and Configuration

### gui.shared.system_factory.collectSeasonProviderHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.shared.system_factory.collectSeniorityAwardViewClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectSeniorityAwardsBannerClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectSeniorityVehicleViewClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### gui.shared.system_factory.collectSharedControllerRepo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, setup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectSpecialQuestsCheckers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.shared.system_factory.collectSquadFinder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectTeamVoipSupport

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectTokenQuestsSubFormatters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.shared.system_factory.collectTrainingRoomExternalHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.shared.system_factory.collectUnitEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pbrType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectUnitEntryPoint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectUnitEntryPointByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pbrType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectUnitMembersOrderKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.collectUserMissionPlugins

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.shared.system_factory.collectVehicleViewStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### gui.shared.system_factory.collectViewsForMonitoring

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.system_factory.defaultdict"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerAdvancedChatComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.shared.system_factory.registerAmmunitionSetupView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerArenaDescrs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, arenaDescrClass)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerAwardControllerHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (handler)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.shared.system_factory.registerAwardControllerHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (handlers)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.shared.system_factory.registerBannerEntryPointLUIRule

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (alias, ruleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerBannerEntryPointValidator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (alias, validator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerBattleButtonManualControl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, handler)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerBattleChanelController

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, battleChanelType, controller)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerBattleControllerRepo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, repoCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerBattleEntry

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaGuiType, resId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerBattleQueueProvider

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, providerCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking, Platform and System Integration

### gui.shared.system_factory.registerBattleResultStatsCtrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType, itemCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerBattleResultsEntryState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType, pbsEntryCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerBattleResultsStatsSorting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType, sortingKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerBattleTipCriteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, criteriaCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerBattleTipsCriteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiTypes, criteriaCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerBattleTooltipsBuilders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (builders)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerBonusPackers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusName, packer)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerBonusTokens

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusTokens)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerC11nMessageLockAliases

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (alias)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerCanSelectPrbEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, itemFun)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerCarouselEventEntryPoint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewID, viewClass)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Platform and System Integration

### gui.shared.system_factory.registerCreditsStatisticsPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (creditsStatisticsPacker)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.shared.system_factory.registerCustomizationHangarDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (handler)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerDisplayedClassTagGetter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, getterFunc)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerDynObjCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaGuiType, dynCache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerDynamicBattleControllerRepo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (repoCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerDynamicLobbyHeaderTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (validator, lobbyHeaderType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerDynamicPetPromoInfoPresenters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (accessor, presenter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerDynamicRandomHangarPresenters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (accessor, presenter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.shared.system_factory.registerDynamicUmgInfoPagePresenters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (accessor, presenter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerDynamicUmgIntroPresenters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (accessor, presenter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerDynamicUmgWinbackPresenters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (accessor, presenter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerDynamicViewsForMonitoring

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dynamicViewsForMonitoring)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerEarnedXpDetailsPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (earnedXpDetailsPacker)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerEntryPoint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actionName, entryPointCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerEquipmentItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (equipmentName, itemCls, replayItemCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerEquipmentTrigger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (equipmentPrefix, itemCls, replayItemCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerFreeXpDetailsPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (freeXpDetailsPacker)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerGameControllers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (controllersList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerGameModeArenaInfoKeys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, gameModeSpecificKeys)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerGamefaceNotifications

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gamefaceNotifications)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.shared.system_factory.registerGuiItemsCacheInvalidators

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (invalidatorsList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerHangarDynamicGuiProvider

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, processor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.shared.system_factory.registerHangarPresetsReader

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reader)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.shared.system_factory.registerHitDirectionController

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, hitDirectionType, hitDirectionPlayerType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerIgnoredModeForAutoSelectVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (modeFlags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Vehicles

### gui.shared.system_factory.registerIngameHelpPagesBuilder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (builder)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerIngameHelpPagesBuilders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (builders)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerLegacyEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pbrType, entityCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerLegacyEntryPoint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actionName, entryPointCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerLegacyEntryPointByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pbrType, entryPointCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerLifecycleHandledSubViews

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (subViews)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerLimitedUIToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerLimitedUITokens

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokensInfos)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerLobbyContexMenuHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (optionID, commandHandler)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.shared.system_factory.registerLobbyContexMenuOptionBuilder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (optionBuilder)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerLobbyHeaderTab

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (alias, tabInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerLobbyTooltipsBuilders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (builders)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerLootBoxAutoOpenSubFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (formatter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerLootBoxAutoOpenSubFormatters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (formatters)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerLootBoxInfoPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (validator, alias)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerLootBoxMainView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (validator, alias)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerLootBoxSystemFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (validator, formatter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerLowPriorityWulfWindows

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (layoutsID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables

### gui.shared.system_factory.registerMenuItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (hangarMode, menuItems)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerMessengerClientFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msgType, formatter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.shared.system_factory.registerMessengerServerFormatter

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.shared.system_factory.registerModeHiddenVehiclesCriteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType, criteria)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Vehicles

### gui.shared.system_factory.registerModeNameKwargsGetterByBonusType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType, prbModeNameKwargsKwargsGetter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerModeNameKwargsGetterByPrb

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbType, prbModeNameKwargsKwargsGetter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerModeNameKwargsGetterByQueue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, queueModeNameKwargsKwargsGetter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking, Platform and System Integration

### gui.shared.system_factory.registerModeSelectorItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbActionName, itemCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerModeSelectorTooltips

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (simpleTooltipIds, contentTooltipsMap)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerNotificationsActionsHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (handlersClasses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Social Features and Communication

### gui.shared.system_factory.registerNotificationsListeners

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (listenerClasses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Social Features and Communication

### gui.shared.system_factory.registerOptimizedViews

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (optimizedViewsSettings)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerPostbattleSquadFinder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, squadFinderClass)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerPrbInviteHtmlFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbType, formatterCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.shared.system_factory.registerPrbInvitesHtmlFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbTypes, formatterCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.shared.system_factory.registerPrbStorage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, storage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerPrebattleHighlightsWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType, window)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerProgressionPresenter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questCategory, itemClsTuplesList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.shared.system_factory.registerQuestBuilder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questBuilder)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.shared.system_factory.registerQuestBuilders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questBuilders)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.shared.system_factory.registerQuestFlag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questFlagType, flagCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.shared.system_factory.registerQuestsGroupSortingFunc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (groupID, sortFunc)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.shared.system_factory.registerQueueEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, queueCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.shared.system_factory.registerReadyVehicleChekers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, listCheckerFunc)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### gui.shared.system_factory.registerReplayModeTag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, replayModeTag)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Replays and Battle Recording

### gui.shared.system_factory.registerReplayRecordMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recordMap)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Replays and Battle Recording

### gui.shared.system_factory.registerScaleformBattlePackages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, packages)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Platform and System Integration

### gui.shared.system_factory.registerScaleformLobbyPackages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (packages)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Platform and System Integration, Resources and Configuration

### gui.shared.system_factory.registerSeasonProviderHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonType, seasonControllerHandler)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.shared.system_factory.registerSeniorityAwardViewClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerSeniorityAwardsBannerClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerSeniorityAwardsExtraRewards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.shared.system_factory.registerSeniorityVehicleViewClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### gui.shared.system_factory.registerSharedControllerRepo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, repoCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerSpecialQuestsCheckers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, checker)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.shared.system_factory.registerSquadFinder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, squadFinderClass, rosterClass)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerTeamVoipSupport

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, status)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerTokenQuestsSubFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (formatter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.shared.system_factory.registerTokenQuestsSubFormatters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (formatters)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.shared.system_factory.registerTokenStyleResources

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (styleID, resources)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerTrainingRoomExternalHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, handler)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.shared.system_factory.registerUnitEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pbrType, entityCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerUnitEntryPoint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actionName, entryPointCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerUnitEntryPointByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pbrType, entryPointCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerUnitMembersOrderKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, unitMembersOrderKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.registerVehicleViewState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewState)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### gui.shared.system_factory.registerViewsForMonitoring

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewsForMonitoring)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.system_factory.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

## Relationships

- gui.shared.system_factory.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.system_factory.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.shared.system_factory.OrderedDict - **DECLARES_METHOD** -> gui.shared.system_factory.OrderedDict.keys (Runtime class dictionary)
- gui.shared.system_factory.OrderedDict - **DECLARES_METHOD** -> gui.shared.system_factory.OrderedDict.iteritems (Runtime class dictionary)
- gui.shared.system_factory.OrderedDict - **DECLARES_METHOD** -> gui.shared.system_factory.OrderedDict.update (Runtime class dictionary)
- gui.shared.system_factory.OrderedDict - **DECLARES_METHOD** -> gui.shared.system_factory.OrderedDict.pop (Runtime class dictionary)
- gui.shared.system_factory.OrderedDict - **DECLARES_METHOD** -> gui.shared.system_factory.OrderedDict.move_to_end (Runtime class dictionary)
- gui.shared.system_factory.OrderedDict - **DECLARES_METHOD** -> gui.shared.system_factory.OrderedDict.popitem (Runtime class dictionary)
- gui.shared.system_factory.OrderedDict - **DECLARES_METHOD** -> gui.shared.system_factory.OrderedDict.copy (Runtime class dictionary)
- gui.shared.system_factory.OrderedDict - **DECLARES_METHOD** -> gui.shared.system_factory.OrderedDict.iterkeys (Runtime class dictionary)
- gui.shared.system_factory.OrderedDict - **DECLARES_METHOD** -> gui.shared.system_factory.OrderedDict.fromkeys (Runtime class dictionary)
- gui.shared.system_factory.OrderedDict - **DECLARES_METHOD** -> gui.shared.system_factory.OrderedDict.setdefault (Runtime class dictionary)
- gui.shared.system_factory.OrderedDict - **DECLARES_METHOD** -> gui.shared.system_factory.OrderedDict.items (Runtime class dictionary)
- gui.shared.system_factory.OrderedDict - **DECLARES_METHOD** -> gui.shared.system_factory.OrderedDict.clear (Runtime class dictionary)
- gui.shared.system_factory.OrderedDict - **DECLARES_METHOD** -> gui.shared.system_factory.OrderedDict.values (Runtime class dictionary)
- gui.shared.system_factory.OrderedDict - **DECLARES_METHOD** -> gui.shared.system_factory.OrderedDict.itervalues (Runtime class dictionary)
- gui.shared.system_factory.ProxyInjection - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.system_factory.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.system_factory.defaultdict - **DECLARES_METHOD** -> gui.shared.system_factory.defaultdict.copy (Runtime class dictionary)
- gui.shared.system_factory - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.system_factory.GuiItemsCacheInvalidatorParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.system_factory.GuiItemsCacheInvalidatorParams - **DECLARES_PROPERTY** -> gui.shared.system_factory.GuiItemsCacheInvalidatorParams.invalidate (Runtime property descriptor)
- gui.shared.system_factory.GuiItemsCacheInvalidatorParams - **DECLARES_METHOD** -> gui.shared.system_factory.GuiItemsCacheInvalidatorParams._make (Runtime class dictionary)
- gui.shared.system_factory.GuiItemsCacheInvalidatorParams - **DECLARES_METHOD** -> gui.shared.system_factory.GuiItemsCacheInvalidatorParams._replace (Runtime class dictionary)
- gui.shared.system_factory.GuiItemsCacheInvalidatorParams - **DECLARES_METHOD** -> gui.shared.system_factory.GuiItemsCacheInvalidatorParams._asdict (Runtime class dictionary)
- gui.shared.system_factory.GuiItemsCacheInvalidatorParams - **DECLARES_PROPERTY** -> gui.shared.system_factory.GuiItemsCacheInvalidatorParams.diff (Runtime property descriptor)
- gui.shared.system_factory.GuiItemsCacheInvalidatorParams - **DECLARES_PROPERTY** -> gui.shared.system_factory.GuiItemsCacheInvalidatorParams.inventory (Runtime property descriptor)
- gui.shared.system_factory.CollectEventsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.system_factory.CollectEventsManager - **DECLARES_METHOD** -> gui.shared.system_factory.CollectEventsManager.addListener (Runtime class dictionary)
- gui.shared.system_factory.CollectEventsManager - **DECLARES_PROPERTY** -> gui.shared.system_factory.CollectEventsManager.handlers (Runtime property descriptor)
- gui.shared.system_factory.CollectEventsManager - **DECLARES_METHOD** -> gui.shared.system_factory.CollectEventsManager.handleEvent (Runtime class dictionary)