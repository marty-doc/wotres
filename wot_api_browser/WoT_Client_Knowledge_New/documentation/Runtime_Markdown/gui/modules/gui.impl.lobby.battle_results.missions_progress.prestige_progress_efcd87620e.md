# gui.impl.lobby.battle_results.missions_progress.prestige_progress

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.battle_results.missions_progress.prestige_progress
- **Objects:** 103
- **Updated:** 2026-12-02 11:10:51

## Objects

### gui.impl.lobby.battle_results.missions_progress.prestige_progress

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_results/missions_progress/prestige_progress.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "Configs", 
    "ILobbyContext", 
    "IProgressionCategoryPresenter", 
    "PrestigeProgressModel", 
    "PrestigeProgressPresenter", 
    "R", 
    "ViewComponent", 
    "args2params", 
    "dependency", 
    "fillPrestigeEmblemModel", 
    "getBattleResults", 
    "hasVehiclePrestige", 
    "showPrestigeVehicleStats"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.Configs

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.Configs"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.IProgressionCategoryPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getPathToResource", 
    "getViewAlias"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.IProgressionCategoryPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.IProgressionCategoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.IProgressionCategoryPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.IProgressionCategoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "PATH", 
    "_initialize", 
    "currentPrestigeEmblemModel", 
    "getCurrentNextLevelXP", 
    "getCurrentPrestigeEmblemModelType", 
    "getCurrentXP", 
    "getGainedXP", 
    "getIsNavigationEnabled", 
    "getNewLvl", 
    "getOldLvl", 
    "getOldNextLvlXP", 
    "getOldPrestigeEmblemModelType", 
    "getOldXP", 
    "getVehCD", 
    "oldPrestigeEmblemModel", 
    "onNavigate", 
    "setCurrentNextLevelXP", 
    "setCurrentXP", 
    "setGainedXP", 
    "setIsNavigationEnabled", 
    "setNewLvl", 
    "setOldLvl", 
    "setOldNextLvlXP", 
    "setOldXP", 
    "setVehCD"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.currentPrestigeEmblemModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getCurrentNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getCurrentPrestigeEmblemModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getCurrentXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getGainedXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getIsNavigationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getNewLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getOldLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getOldNextLvlXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getOldPrestigeEmblemModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getOldXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getVehCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.oldPrestigeEmblemModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setCurrentNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setCurrentXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setGainedXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setIsNavigationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setNewLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setOldLvl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setOldNextLvlXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setOldXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setVehCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_PrestigeProgressPresenter__lobbyContext", 
    "_PrestigeProgressPresenter__onNavigate", 
    "_PrestigeProgressPresenter__onServerSettingChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_updateModel", 
    "_updateProgress", 
    "getPathToResource", 
    "getViewAlias", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter._PrestigeProgressPresenter__onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter._PrestigeProgressPresenter__onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter._updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.fillPrestigeEmblemModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model, level, vehCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.getBattleResults

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.hasVehiclePrestige

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.prestige_progress.showPrestigeVehicleStats

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Vehicles

## Relationships

- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter - **INHERITS** -> gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter._updateProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter._PrestigeProgressPresenter__onNavigate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressPresenter._PrestigeProgressPresenter__onServerSettingChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.IProgressionCategoryPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.IProgressionCategoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.IProgressionCategoryPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.IProgressionCategoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.IProgressionCategoryPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setGainedXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setCurrentXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getOldPrestigeEmblemModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.currentPrestigeEmblemModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getOldNextLvlXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setIsNavigationEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setOldXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getCurrentNextLevelXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getVehCD (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setOldNextLvlXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setCurrentNextLevelXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getGainedXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getIsNavigationEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setOldLvl (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.oldPrestigeEmblemModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setVehCD (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getOldXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getCurrentPrestigeEmblemModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.setNewLvl (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getOldLvl (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getNewLvl (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.PrestigeProgressModel.getCurrentXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.prestige_progress.Configs - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.prestige_progress.Configs._member_type_ (Runtime class dictionary)