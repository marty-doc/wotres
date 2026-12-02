# gui.Scaleform.daapi.view.lobby.lobby_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.lobby_constants
- **Objects:** 56
- **Updated:** 2026-12-02 11:01:32

## Objects

### gui.Scaleform.daapi.view.lobby.lobby_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/lobby_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "DEFAULT_SETTINGS_ALIAS", 
    "IPlatoonController", 
    "SETTINGS_WINDOWS_MAP", 
    "USER", 
    "VIEW_ALIAS", 
    "absolute_import", 
    "dependency", 
    "getSettingsWindowAlias", 
    "registerSettingsWindow", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.DEFAULT_SETTINGS_ALIAS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

settingsWindow

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

**Additional Topics:** Entities and Components

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

**Additional Topics:** Entities and Components

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController"
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.USER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ADD_TO_FRIENDS", 
    "ADD_TO_IGNORED", 
    "CLAN_INFO", 
    "COPY_TO_CLIPBOARD", 
    "CREATE_BATTLE_ROYALE_SQUAD", 
    "CREATE_EVENT_SQUAD", 
    "CREATE_MAPBOX_SQUAD", 
    "CREATE_PRIVATE_CHANNEL", 
    "CREATE_SQUAD", 
    "END_REFERRAL_COMPANY", 
    "INFO", 
    "INVITE", 
    "REMOVE_FROM_FRIENDS", 
    "REMOVE_FROM_IGNORED", 
    "REQUEST_FRIENDSHIP", 
    "SEND_CLAN_INVITE", 
    "SET_MUTED", 
    "UNSET_MUTED", 
    "VEHICLE_INFO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.VIEW_ALIAS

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

### gui.Scaleform.daapi.view.lobby.lobby_constants.getSettingsWindowAlias

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.lobby_constants.registerSettingsWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, viewAlias)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.lobby_constants - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.lobby_constants.USER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.lobby_constants - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.lobby_constants.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.startSearch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_constants.IPlatoonController.getQueueType (Runtime class dictionary)