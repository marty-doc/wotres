# gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow
- **Objects:** 76
- **Updated:** 2026-12-02 11:02:18

## Objects

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingSettingsWindow.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ArenaType", 
    "ArenasCache", 
    "CONFIG_KEYS_FOR_UPDATE", 
    "Configs", 
    "EVENT_BUS_SCOPE", 
    "IItemsCache", 
    "ILobbyContext", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "PREBATTLE_TYPE", 
    "R", 
    "TrainingSettingsWindow", 
    "TrainingWindowMeta", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "events", 
    "gameplay_ctx", 
    "getAllTrainingRoomHandlers", 
    "getArenaImage", 
    "getTrainingBattleRoundLimits", 
    "getTrainingRoomHandler", 
    "prbEntityProperty", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ArenasCache__getArenaTypeName", 
    "_ArenasCache__getHandlerForArenaTypeName", 
    "_ArenasCache__isArenaSuitableForTraining", 
    "_ArenasCache__lobbyCtx", 
    "build", 
    "cache", 
    "fini"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache._ArenasCache__getArenaTypeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arena)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache._ArenasCache__getHandlerForArenaTypeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache._ArenasCache__isArenaSuitableForTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arena)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache.build

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache.cache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.Configs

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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.Configs"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_TrainingSettingsWindow__isDescriptionEnabled", 
    "_TrainingSettingsWindow__lobbyContext", 
    "_TrainingSettingsWindow__onServerSettingsChange", 
    "_TrainingSettingsWindow__updateVO", 
    "_dispose", 
    "_populate", 
    "getInfo", 
    "itemsCache", 
    "onWindowClose", 
    "prbEntity", 
    "updateTrainingRoom"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow._TrainingSettingsWindow__isDescriptionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow._TrainingSettingsWindow__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow._TrainingSettingsWindow__updateVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow.getInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow.updateTrainingRoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, time, isPrivate, description)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setDataS", 
    "updateTrainingRoom"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingWindowMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info, mapsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingWindowMeta.updateTrainingRoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, time, isPrivate, description)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.getAllTrainingRoomHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.getArenaImage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.getTrainingBattleRoundLimits

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (accountAttrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.getTrainingRoomHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.prbEntityProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache.cache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache._ArenasCache__isArenaSuitableForTraining (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache._ArenasCache__getArenaTypeName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache._ArenasCache__getHandlerForArenaTypeName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ArenasCache.build (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.prbEntityProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow - **IMPORTS** -> account_helpers.gameplay_ctx (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow - **IMPORTS** -> ArenaType (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow - **INHERITS** -> gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow.getInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow._TrainingSettingsWindow__updateVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow.prbEntity (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow._TrainingSettingsWindow__onServerSettingsChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow._TrainingSettingsWindow__isDescriptionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingSettingsWindow.updateTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingWindowMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingWindowMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.TrainingWindowMeta.updateTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.Configs - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.Configs._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)