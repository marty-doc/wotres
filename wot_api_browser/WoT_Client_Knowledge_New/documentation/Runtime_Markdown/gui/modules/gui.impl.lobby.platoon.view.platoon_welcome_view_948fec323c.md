# gui.impl.lobby.platoon.view.platoon_welcome_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.platoon.view.platoon_welcome_view
- **Objects:** 214
- **Updated:** 2026-12-02 11:13:07

## Objects

### gui.impl.lobby.platoon.view.platoon_welcome_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/platoon/view/platoon_welcome_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "AlertTooltip", 
    "BonusState", 
    "Configs", 
    "ILobbyContext", 
    "IPlatoonController", 
    "PlatoonDropdownEvent", 
    "PlatoonDropdownModel", 
    "QUEUE_TYPE", 
    "R", 
    "REQUEST_TYPE", 
    "SearchView", 
    "SquadBonusTooltipContent", 
    "TiersFilterSubview", 
    "TiersLimitSubview", 
    "ViewImpl", 
    "ViewSettings", 
    "WelcomeView", 
    "_logger", 
    "backport", 
    "dependency", 
    "g_eventBus", 
    "getPlatoonBonusState", 
    "logging", 
    "strButtons"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.AlertTooltip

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

### gui.impl.lobby.platoon.view.platoon_welcome_view.AlertTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.AlertTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.AlertTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.AlertTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.BonusState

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

### gui.impl.lobby.platoon.view.platoon_welcome_view.Configs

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

### gui.impl.lobby.platoon.view.platoon_welcome_view.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.Configs"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Security and Validation

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "NAME"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_initialize", 
    "createPlatoon", 
    "createPlatoonForSeven", 
    "createPlatoonForTwo", 
    "findPlatoon", 
    "getBackgroundImage", 
    "getBattleType", 
    "getCreatePlatoonForSevenType", 
    "getCreatePlatoonForTwoType", 
    "getCreatePlatoonType", 
    "getFindPlatoonType", 
    "getHasCreditsBonus", 
    "getHasXpBonus", 
    "getIsRibbonVisible", 
    "getIsSettingsVisible", 
    "onOutsideClick", 
    "setBackgroundImage", 
    "setBattleType", 
    "setHasCreditsBonus", 
    "setHasXpBonus", 
    "setIsRibbonVisible", 
    "setIsSettingsVisible"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.createPlatoon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.createPlatoonForSeven

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.createPlatoonForTwo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.findPlatoon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getBackgroundImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getCreatePlatoonForSevenType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getCreatePlatoonForTwoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getCreatePlatoonType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getFindPlatoonType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getHasCreditsBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getHasXpBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getIsRibbonVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getIsSettingsVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.setBackgroundImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.setBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.setHasCreditsBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.setHasXpBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.setIsRibbonVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.setIsSettingsVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_welcome_view.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.platoon.view.platoon_welcome_view.R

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

### gui.impl.lobby.platoon.view.platoon_welcome_view.REQUEST_TYPE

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

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "QUEUE_INFO_UPDATE_TIME", 
    "_SearchView__addListeners", 
    "_SearchView__askForPlayerQueueInfo", 
    "_SearchView__cancelSearch", 
    "_SearchView__initButtons", 
    "_SearchView__onOutsideClick", 
    "_SearchView__onQueueInfoReceived", 
    "_SearchView__platoonCtrl", 
    "_SearchView__removeListeners", 
    "_SearchView__updateEstimatedTime", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_layoutID", 
    "_onLoading", 
    "_setBackgroundImage", 
    "_viewModelClass", 
    "createToolTipContent", 
    "getPrbEntityType", 
    "resetState", 
    "searchTimestamp", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__askForPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__initButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__onOutsideClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__onQueueInfoReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__updateEstimatedTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._setBackgroundImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._viewModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView.resetState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.SquadBonusTooltipContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_SquadBonusTooltipContent__eventsCache", 
    "_SquadBonusTooltipContent__hangarGuiCtrl", 
    "_SquadBonusTooltipContent__lobbyContext", 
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

### gui.impl.lobby.platoon.view.platoon_welcome_view.SquadBonusTooltipContent._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SquadBonusTooltipContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.SquadBonusTooltipContent.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SquadBonusTooltipContent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_TiersFilterSubview__addListeners", 
    "_TiersFilterSubview__createTierButton", 
    "_TiersFilterSubview__isTierAvailable", 
    "_TiersFilterSubview__itemsCache", 
    "_TiersFilterSubview__lobbyContext", 
    "_TiersFilterSubview__onSettingsChanged", 
    "_TiersFilterSubview__onSwitchTier", 
    "_TiersFilterSubview__onSwitchVoiceChat", 
    "_TiersFilterSubview__platoonCtrl", 
    "_TiersFilterSubview__removeListeners", 
    "_TiersFilterSubview__settingsCore", 
    "_TiersFilterSubview__updateTierSettings", 
    "_TiersFilterSubview__updateVoiceChat", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__createTierButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tierArray, tier, isTierAvailable, isSelected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__isTierAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__onSwitchTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__onSwitchVoiceChat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__updateTierSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__updateVoiceChat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview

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

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__onMembersUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__onReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__onShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__updateSettingsButtonIsPressedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__updateTierFilterString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview.hideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview.resetState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview.setShowCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl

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

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings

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

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_WelcomeView__lobbyContext", 
    "_WelcomeView__onAvailableTiersForSearchChanged", 
    "_WelcomeView__onCreate", 
    "_WelcomeView__onServerSettingsChange", 
    "_WelcomeView__platoonCtrl", 
    "_WelcomeView__showSettingsCallback", 
    "_WelcomeView__updateFindButton", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_finalize", 
    "_initButtons", 
    "_layoutID", 
    "_onFind", 
    "_onLoading", 
    "_onOutsideClick", 
    "_removeListeners", 
    "_setBattleTypeRelatedProps", 
    "_viewModelClass", 
    "createToolTipContent", 
    "getPrbEntityType", 
    "hideSettings", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._WelcomeView__onAvailableTiersForSearchChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._WelcomeView__onCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._WelcomeView__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._WelcomeView__showSettingsCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._WelcomeView__updateFindButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._initButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._onFind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._onOutsideClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._setBattleTypeRelatedProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._viewModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView.hideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view._logger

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

### gui.impl.lobby.platoon.view.platoon_welcome_view.getPlatoonBonusState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_welcome_view.strButtons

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

## Relationships

- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__onSwitchVoiceChat (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__isTierAvailable (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__onSwitchTier (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__createTierButton (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__updateTierSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__updateVoiceChat (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__onSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.AlertTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.AlertTooltip - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.AlertTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.AlertTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_welcome_view.AlertTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__initButtons (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__updateEstimatedTime (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__onQueueInfoReceived (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__onOutsideClick (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__cancelSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._viewModelClass (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._setBackgroundImage (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__askForPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView.resetState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SquadBonusTooltipContent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SquadBonusTooltipContent - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.SquadBonusTooltipContent._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SquadBonusTooltipContent - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_welcome_view.SquadBonusTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.platoon.view.platoon_welcome_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__updateViewModel (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__onMembersUpdate (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__onSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview.setShowCallback (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview.hideSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview.resetState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__updateSettingsButtonIsPressedState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__onShow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__onReset (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__updateTierFilterString (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_welcome_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_welcome_view.BonusState - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.setHasXpBonus (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.createPlatoonForTwo (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getCreatePlatoonForSevenType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getCreatePlatoonForTwoType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getHasCreditsBonus (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.setIsSettingsVisible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getFindPlatoonType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.setBattleType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.setHasCreditsBonus (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getBackgroundImage (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.createPlatoon (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getCreatePlatoonType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.createPlatoonForSeven (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getIsSettingsVisible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getHasXpBonus (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.setBackgroundImage (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getIsRibbonVisible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.setIsRibbonVisible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.findPlatoon (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getBattleType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.REQUEST_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._WelcomeView__onAvailableTiersForSearchChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._initButtons (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView.hideSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._setBattleTypeRelatedProps (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._WelcomeView__onCreate (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._viewModelClass (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._onFind (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._WelcomeView__updateFindButton (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._WelcomeView__showSettingsCallback (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._onOutsideClick (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._WelcomeView__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.Configs - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.Configs._member_type_ (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getQueueType (Runtime class dictionary)