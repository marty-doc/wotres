# story_mode.gui.game_control.story_mode_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/story_mode.gui.game_control.story_mode_controller
- **Objects:** 350
- **Updated:** 2026-12-02 11:22:54

## Objects

### story_mode.gui.game_control.story_mode_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/game_control/story_mode_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 89, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AccountCommands", 
    "AccountSyncData", 
    "BattleMetricsLogger", 
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "EventMissionSelector", 
    "GAMEMODE_DEFAULT", 
    "GAMEMODE_GROUP", 
    "IAppLoader", 
    "IBattleResultsService", 
    "IBattleSessionProvider", 
    "IGlobalListener", 
    "IItemsCache", 
    "ILobbyContext", 
    "INFO_PAGE_STORY_MODE", 
    "INFO_PAGE_STORY_MODE_EVENT", 
    "ISettingsCore", 
    "IStatisticsCollector", 
    "IStoryModeController", 
    "IUILoggingCore", 
    "IWebController", 
    "LOGGER_NAME", 
    "MissionId", 
    "MissionModel", 
    "MissionType", 
    "MissionsModel", 
    "OnceOnlyHints", 
    "OverrideData", 
    "PLAYER_TEAM_RESULT", 
    "PREBATTLE_ACTION_NAME", 
    "PROGRESS_PDATA_KEY", 
    "PrbAction", 
    "QUEUE_TYPE", 
    "R", 
    "RequestResultsContext", 
    "SM_CONGRATULATIONS_MESSAGE", 
    "SOUND_REMAPPING", 
    "STORY_MODE_AB_FEATURE", 
    "STORY_MODE_BONUS_TYPES", 
    "STORY_MODE_PDATA_KEY", 
    "SYS_MESSAGE_TYPE", 
    "ServerSettings", 
    "SettingsModel", 
    "SoundsController", 
    "StoryModeController", 
    "StoryModeNameFormatter", 
    "StoryModeOverrideData", 
    "UseStoryModeFading", 
    "VIEW_ALIAS", 
    "WWISE", 
    "WindowLayer", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "app_loader", 
    "dependency", 
    "eventEntryPointValidator", 
    "events", 
    "g_eventBus", 
    "g_messengerEvents", 
    "g_playerEvents", 
    "g_prbLoader", 
    "getClientSettings", 
    "getLogger", 
    "getMissionNewSeenId", 
    "isMissionCompleted", 
    "isMissionDisabledByABGroup", 
    "isNewbieAdvertisingScreenSeen", 
    "isPlayerAccount", 
    "isPlayerAvatar", 
    "isTaskCompleted", 
    "missionsSchema", 
    "newbieEntryPointValidator", 
    "prbDispatcherProperty", 
    "prbEntityProperty", 
    "setMissionNewSeenId", 
    "settingsSchema", 
    "showNewbieAdvertisingWindow", 
    "synchronizeDicts", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ARENA_BONUS_TYPE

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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.BattleMetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_defaultLogger", 
    "_loggers", 
    "initialize", 
    "log", 
    "statsCollector"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.BattleMetricsLogger.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.BattleMetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.BattleMetricsLogger.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.BattleMetricsLogger"
}

**Additional Topics:** Logging and Diagnostics, Statistics and Analytics, Battle Logic, Battle Modes and Scenarios

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Visual Effects, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.INFO_PAGE_STORY_MODE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

infoPageStoryMode

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.INFO_PAGE_STORY_MODE_EVENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

infoPageStoryMode_event

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.game_control.story_mode_controller.IStatisticsCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "fini", 
    "getSessionData", 
    "getStatistics", 
    "init", 
    "needCollectSessionData", 
    "needCollectSystemData", 
    "noteHangarLoadingState", 
    "noteLastArenaData", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.getSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.needCollectSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.needCollectSystemData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.noteHangarLoadingState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.noteLastArenaData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.update

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.game_control.story_mode_controller.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Security and Validation

### story_mode.gui.game_control.story_mode_controller.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.game_control.story_mode_controller.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.LOGGER_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

story_mode

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Logging and Diagnostics

### story_mode.gui.game_control.story_mode_controller.MissionId

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "FIVE", 
    "FOUR", 
    "ONE", 
    "SEVEN", 
    "SIX", 
    "THREE", 
    "TWO", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.game_control.story_mode_controller.MissionId._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.MissionId"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.game_control.story_mode_controller.MissionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "bonusType", 
    "difficulty", 
    "disabledTimer", 
    "displayName", 
    "enabled", 
    "geometry", 
    "getBattlesToUnlock", 
    "getLockReason", 
    "getMissionReward", 
    "getSwitchVehicles", 
    "getTask", 
    "getTaskConditionValues", 
    "getTasksReward", 
    "getUnlockedTasks", 
    "hasOutroVideo", 
    "isEvent", 
    "missionId", 
    "missionLocker", 
    "missionType", 
    "newbieBattlesMax", 
    "newbieBattlesMin", 
    "reward", 
    "showRewardInBattleResults", 
    "sounds", 
    "spawnGroup", 
    "switchVehicles", 
    "tasks", 
    "unlockMission", 
    "vehicle"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.game_control.story_mode_controller.MissionModel.getBattlesToUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.MissionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.MissionModel.getMissionReward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.game_control.story_mode_controller.MissionModel.getTasksReward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.game_control.story_mode_controller.MissionsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_eventMissions", 
    "_lastMissionId", 
    "_missionsById", 
    "_regularMissions", 
    "filter", 
    "getMission", 
    "isEvent", 
    "isEventEnabled", 
    "isOnboarding", 
    "missions", 
    "onboarding", 
    "onboardingLastMissionId"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.game_control.story_mode_controller.MissionsModel.filter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.MissionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.game_control.story_mode_controller.MissionsModel.getMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.MissionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.game_control.story_mode_controller.MissionsModel.isEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.MissionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.game_control.story_mode_controller.MissionsModel.isEventEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.MissionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.game_control.story_mode_controller.MissionsModel.isOnboarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.MissionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.game_control.story_mode_controller.MissionsModel.onboardingLastMissionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.MissionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.game_control.story_mode_controller.OnceOnlyHints

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "ACCOUNT_BUTTON_HINT", 
    "ACHIEVEMENTS_HANGAR_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT_SMALL", 
    "AMMUNITION_FILTER_HINT", 
    "ANIMATED_DOGTAG_HANGAR_HINT", 
    "ANIMATED_DOGTAG_PROFILE_HINT", 
    "BADGE_PAGE_NEW_SUFFIX_BADGE_HINT", 
    "BATTLE_MATTERS_ENTRY_POINT_BUTTON_HINT", 
    "BATTLE_MATTERS_FIGHT_BUTTON_HINT", 
    "BATTLE_ROYALE_DYNAMIC_PLATOON_SUB_MODE_HINT", 
    "BATTLE_SESSION_UP_BUTTON_TOURNAMENT_HINT", 
    "BLUEPRINTS_RESEARCH_BUTTON_HINT", 
    "BLUEPRINTS_RESEARCH_CONVERT_BUTTON_HINT", 
    "BLUEPRINTS_SWITCHBUTTON_HINT", 
    "BLUEPRINTS_TECHTREE_CONVERT_BUTTON_HINT", 
    "BLUEPRINT_SCREEN_CONVERT_FRAGMENT_HINT", 
    "C11N_AUTOPROLONGATION_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_BUTTON_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_BUTTON_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_HINT", 
    "C11N_VEHICLE_LIST_HINT", 
    "COMPARE_MODIFICATIONS_PANEL_HINT", 
    "COMPARE_SPECIALIZATION_BUTTON_HINT", 
    "CREW_BOOKS_MENTORING_LICENSE_HINT", 
    "CREW_BOOKS_POST_PROGRESSION_HINT", 
    "CREW_OPERATION_BTN_HINT", 
    "CUSTOMIZATION_SLOTS_HINT", 
    "DOGTAG_HANGAR_HINT", 
    "DOGTAG_PROFILE_HINT", 
    "EPIC_RESERVES_SLOT_HINT", 
    "FALLOUT_QUESTS_TAB", 
    "FL_SCENARIO_HINT", 
    "FL_SCENARIO_HINT_SMALL", 
    "HANGAR_HAVE_NEW_BADGE_HINT", 
    "HANGAR_HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HANGAR_MANUAL_HINT", 
    "HAVE_NEW_BADGE_HINT", 
    "HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HERO_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "HOLD_SHEET_HINT", 
    "MAPS_TRAINING_NEWBIE_HINT", 
    "MODERNIZED_SETUP_TAB_HINT", 
    "MODE_SELECTOR_WIDGETS_BTN_HINT", 
    "NEW_C11N_SECTION_HINT", 
    "OPT_DEV_DRAG_AND_DROP_HINT", 
    "PAUSE_HINT", 
    "PERSONAL_TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "PLATOON_BTN_HINT", 
    "RESEARCH_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "SESSION_STATS_OPEN_BTN_HINT", 
    "SESSION_STATS_SETTINGS_BTN_HINT", 
    "SHOP_TRADE_IN_HINT", 
    "SOUND_BUTTONEX_HINT", 
    "SUMMARY_CUSTOMIZATION_BUTTON_HINT", 
    "SWITCH_EQUIPMENT_AUXILIARY_LOADOUT_HINT", 
    "SWITCH_EQUIPMENT_ESSENTIALS_LOADOUT_HINT", 
    "TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VDAY_DIFFICULTY_HINT", 
    "VEHICLE_C11N_FILTER_HINT", 
    "VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VEHICLE_PREVIEW_MODULES_BUTTON_HINT", 
    "VEHICLE_PREVIEW_POST_PROGRESSION_BUTTON_HINT", 
    "VEH_COMPARE_CONFIG_HINT", 
    "WOTPLUS_HANGAR_HINT", 
    "WOTPLUS_PROFILE_HINT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.OverrideData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_OverrideData__args", 
    "_OverrideData__kwargs", 
    "_OverrideData__loadParams", 
    "args", 
    "checkCondition", 
    "getFadeCtx", 
    "kwargs", 
    "loadParams", 
    "prepareAdditionalParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.OverrideData.args

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.OverrideData"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.OverrideData.checkCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.OverrideData"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.OverrideData.getFadeCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.OverrideData"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.OverrideData.kwargs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.OverrideData"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.OverrideData.loadParams

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.OverrideData"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.OverrideData.prepareAdditionalParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.OverrideData"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.PLAYER_TEAM_RESULT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFEAT", 
    "DRAW", 
    "ENDED", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STORY_MODE", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.PREBATTLE_ACTION_NAME._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.PREBATTLE_ACTION_NAME"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.PrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.QUEUE_TYPE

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.game_control.story_mode_controller.SM_CONGRATULATIONS_MESSAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

StoryModeCongratulationsMessage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.STORY_MODE_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

storyMode

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 201, 
  "attribute_names": [
    "_ServerSettings__getGlobalSetting", 
    "_ServerSettings__updateABFeatureTestConfig", 
    "_ServerSettings__updateAdvancedAchievementsConfig", 
    "_ServerSettings__updateBattleMatters", 
    "_ServerSettings__updateBattleRoyale", 
    "_ServerSettings__updateBlueprints", 
    "_ServerSettings__updateBlueprintsConvertSaleConfig", 
    "_ServerSettings__updateClanProfile", 
    "_ServerSettings__updateCollectionsConfig", 
    "_ServerSettings__updateEULA", 
    "_ServerSettings__updateEasyTankEquipConfig", 
    "_ServerSettings__updateEpic", 
    "_ServerSettings__updateEventBattles", 
    "_ServerSettings__updateExchangeRates", 
    "_ServerSettings__updateGiftSystemConfig", 
    "_ServerSettings__updateIngameTournamentConfig", 
    "_ServerSettings__updateLimitedUIConfig", 
    "_ServerSettings__updateLiveOpsWebEventsConfig", 
    "_ServerSettings__updateLootBoxSystemConfig", 
    "_ServerSettings__updateLootBoxesTooltipConfig", 
    "_ServerSettings__updateMapbox", 
    "_ServerSettings__updatePeripheryRoutingConfig", 
    "_ServerSettings__updatePersonalReserves", 
    "_ServerSettings__updatePlayLimitsConfig", 
    "_ServerSettings__updatePreBattleHighlightsConfig", 
    "_ServerSettings__updatePreModerationConfig", 
    "_ServerSettings__updatePrestigeMilestonesConfig", 
    "_ServerSettings__updateProgressiveReward", 
    "_ServerSettings__updateRanked", 
    "_ServerSettings__updateReactiveCommunicationConfig", 
    "_ServerSettings__updateReferralProgramConfig", 
    "_ServerSettings__updateSeniorityAwards", 
    "_ServerSettings__updateShop", 
    "_ServerSettings__updateSquadBonus", 
    "_ServerSettings__updateSteamShadeConfig", 
    "_ServerSettings__updateTournamentsConfig", 
    "_ServerSettings__updateUILogging", 
    "_ServerSettings__updateUnitAssemblerConfig", 
    "_ServerSettings__updateVehiclePostProgressionConfig", 
    "_ServerSettings__updateW2GTConfig", 
    "_ServerSettings__updateWgcg", 
    "_ServerSettings__updateWgnp", 
    "_ServerSettings__updateWinbackConfig", 
    "abFeatureTestConfig", 
    "advancedAchievementsConfig", 
    "battleMattersConfig", 
    "battleRoyale", 
    "blueprintsConfig", 
    "bwHallOfFame", 
    "challengesConfig", 
    "clanProfile", 
    "clear", 
    "collectionsConfig", 
    "eSportCurrentSeason", 
    "elenUpdateInterval", 
    "epicBattles", 
    "epicMetaGame", 
    "eula", 
    "eventBattlesConfig", 
    "exchangeRates", 
    "fileServer", 
    "frontline", 
    "getAchievements20GeneralConfig", 
    "getActiveTestConfirmationConfig", 
    "getAdditionalBonusConfig", 
    "getBattlePassConfig", 
    "getBlueprintsConvertSaleConfig", 
    "getClansConfig", 
    "getConfigModel", 
    "getCrystalRewardConfig", 
    "getCustomizationQuestsConfig", 
    "getDailyQuestConfig", 
    "getDisabledPMOperations", 
    "getDisabledPersonalMissions", 
    "getDogTagsConfig", 
    "getEasyTankEquip", 
    "getHeroVehicles", 
    "getLootBoxConfig", 
    "getLootBoxSystemConfig", 
    "getLootBoxesTooltipConfig", 
    "getMagneticAutoAimConfig", 
    "getMarathonConfig", 
    "getMiscGUISettings", 
    "getOptionalDevicesUsageConfig", 
    "getPetSystemConfig", 
    "getPiggyBankConfig", 
    "getPreferredMapsConfig", 
    "getPremQuestsConfig", 
    "getPremiumCreditsBonus", 
    "getPremiumXPBonus", 
    "getProgressiveRewardConfig", 
    "getRandomBattleLevelsForDemonstrator", 
    "getRandomMapsForDemonstrator", 
    "getReactiveCommunicationConfig", 
    "getSeniorityAwardsConfig", 
    "getSettings", 
    "getSquadRestrictions", 
    "getTradeInConfig", 
    "giftSystemConfig", 
    "ingameTournamentConfig", 
    "isAnonymizerEnabled", 
    "isAutoSellCheckBoxEnabled", 
    "isBattleBoostersEnabled", 
    "isBattleNotifierEnabled", 
    "isBlueprintDataChangedInDiff", 
    "isChatEnabled", 
    "isCollectorVehicleEnabled", 
    "isCommandBattleEnabled", 
    "isCrewBooksPurchaseEnabled", 
    "isCrewBooksSaleEnabled", 
    "isCustomizationEnabled", 
    "isDogTagComponentUnlockingEnabled", 
    "isDogTagCustomizationScreenEnabled", 
    "isDogTagEnabled", 
    "isDogTagInBattleEnabled", 
    "isDogTagInPostBattleEnabled", 
    "isDogTagsBattleMarkerEnabled", 
    "isElenEnabled", 
    "isEpicBattleEnabled", 
    "isEpicRandomAchievementsEnabled", 
    "isEpicRandomEnabled", 
    "isEpicRandomMarkOfMasteryEnabled", 
    "isEpicRandomMarksOnGunEnabled", 
    "isFieldPostEnabled", 
    "isGlobalMapEnabled", 
    "isHangarGeneralChatEnabled", 
    "isHofEnabled", 
    "isJunkCrewConversionEnabled", 
    "isLeaguesEnabled", 
    "isLegacyModeSelectorEnabled", 
    "isLinkWithHoFEnabled", 
    "isLootBoxEnabled", 
    "isLootBoxesEnabled", 
    "isManualEnabled", 
    "isMapsTrainingEnabled", 
    "isMentoringLicenseEnabled", 
    "isNationChangeEnabled", 
    "isOffersEnabled", 
    "isPMBattleProgressEnabled", 
    "isPersonalMissionsEnabled", 
    "isPhysicsSoundEnabled", 
    "isPlayerSubscriptionsEnabled", 
    "isPlayerSubscriptionsEntrypointHidden", 
    "isPreferredMapsEnabled", 
    "isPremiumInPostBattleEnabled", 
    "isPromoLoggingEnabled", 
    "isReferralProgramEnabled", 
    "isSandboxEnabled", 
    "isSessionStatsEnabled", 
    "isShopDataChangedInDiff", 
    "isSkillComponentsEnabled", 
    "isStorageEnabled", 
    "isStrongholdsEnabled", 
    "isTankmanRestoreEnabled", 
    "isTelecomRentalsEnabled", 
    "isTournamentEnabled", 
    "isTrainingBattleEnabled", 
    "isTrophyDevicesEnabled", 
    "isVehicleComparingEnabled", 
    "isVehicleRestoreEnabled", 
    "isWTREnabled", 
    "limitedUIConfig", 
    "liveOpsWebEventsConfig", 
    "lootBoxesTooltipConfig", 
    "mapbox", 
    "pbhConfig", 
    "peripheryRoutingConfig", 
    "personalReservesConfig", 
    "playLimitsConfig", 
    "preModerationConfig", 
    "prestigeConfig", 
    "prestigeMilestonesConfig", 
    "productCatalog", 
    "rankedBattles", 
    "recertificationFormState", 
    "referralProgramConfig", 
    "regionals", 
    "rewardBookId", 
    "roaming", 
    "set", 
    "shop", 
    "spgRedesignFeatures", 
    "squadPremiumBonus", 
    "steamShadeConfig", 
    "stronghold", 
    "telecomConfig", 
    "tournament", 
    "uiLogging", 
    "unitAssemblerConfig", 
    "update", 
    "vehiclePostProgression", 
    "w2gtConfig", 
    "wgcg", 
    "wgnp", 
    "winbackConfig", 
    "xppToConvert"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__getGlobalSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateABFeatureTestConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateAdvancedAchievementsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateBattleMatters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateBattleRoyale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateBlueprints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateBlueprintsConvertSaleConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateClanProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateCollectionsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateEULA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateEasyTankEquipConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateEpic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateEventBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateExchangeRates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateGiftSystemConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateIngameTournamentConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Clans and Team Play, Client-Server Communication

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateLimitedUIConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateLiveOpsWebEventsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateLootBoxSystemConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateLootBoxesTooltipConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateMapbox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updatePeripheryRoutingConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updatePersonalReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updatePlayLimitsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updatePreBattleHighlightsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updatePreModerationConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updatePrestigeMilestonesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateRanked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateReactiveCommunicationConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateReferralProgramConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateSeniorityAwards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateSquadBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sourceSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateSteamShadeConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateTournamentsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Clans and Team Play, Client-Server Communication

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateUILogging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateUnitAssemblerConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateVehiclePostProgressionConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateW2GTConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateWgcg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateWgnp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateWinbackConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.abFeatureTestConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.advancedAchievementsConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.battleMattersConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### story_mode.gui.game_control.story_mode_controller.ServerSettings.battleRoyale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.blueprintsConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.bwHallOfFame

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.challengesConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.clanProfile

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.collectionsConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.eSportCurrentSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.elenUpdateInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.epicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.epicMetaGame

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.eula

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.eventBattlesConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration, Battle Logic, Client-Server Communication

### story_mode.gui.game_control.story_mode_controller.ServerSettings.exchangeRates

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.fileServer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.frontline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getAchievements20GeneralConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getActiveTestConfirmationConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getAdditionalBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getBattlePassConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getBlueprintsConvertSaleConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getClansConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Clans and Team Play, Client-Server Communication

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getConfigModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getCrystalRewardConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getCustomizationQuestsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Vehicle Customization

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getDailyQuestConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getDisabledPMOperations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getDisabledPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getDogTagsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getEasyTankEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getHeroVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getLootBoxConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getLootBoxSystemConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getLootBoxesTooltipConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getMagneticAutoAimConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getMarathonConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getMiscGUISettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getOptionalDevicesUsageConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getPetSystemConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getPiggyBankConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getPreferredMapsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getPremQuestsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getPremiumCreditsBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getPremiumXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getProgressiveRewardConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getRandomBattleLevelsForDemonstrator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getRandomMapsForDemonstrator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getReactiveCommunicationConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getSeniorityAwardsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getSquadRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.getTradeInConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.giftSystemConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.ingameTournamentConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Clans and Team Play, Client-Server Communication

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isAnonymizerEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isAutoSellCheckBoxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isBattleBoostersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isBattleNotifierEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isBlueprintDataChangedInDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isChatEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isCollectorVehicleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isCommandBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isCrewBooksPurchaseEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Crew and Skills, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isCrewBooksSaleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Crew and Skills, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Vehicle Customization, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isDogTagComponentUnlockingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isDogTagCustomizationScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Client-Server Communication, Vehicle Customization

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isDogTagEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isDogTagInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isDogTagInPostBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isDogTagsBattleMarkerEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isElenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isEpicBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isEpicRandomAchievementsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isEpicRandomEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isEpicRandomMarkOfMasteryEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isEpicRandomMarksOnGunEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isFieldPostEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isGlobalMapEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isHangarGeneralChatEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isHofEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isJunkCrewConversionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Crew and Skills, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isLeaguesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isLegacyModeSelectorEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isLinkWithHoFEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isLootBoxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isLootBoxesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isManualEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isMapsTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isMentoringLicenseEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isNationChangeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isOffersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isPMBattleProgressEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isPersonalMissionsEnabled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isPhysicsSoundEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isPlayerSubscriptionsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isPlayerSubscriptionsEntrypointHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isPreferredMapsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isPremiumInPostBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isPromoLoggingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isReferralProgramEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isSandboxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isSessionStatsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isShopDataChangedInDiff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isSkillComponentsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Client-Server Communication, Crew and Skills

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isStorageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isStrongholdsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isTankmanRestoreEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isTelecomRentalsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isTournamentEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isTrainingBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isTrophyDevicesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Client-Server Communication, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isVehicleComparingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isVehicleRestoreEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.isWTREnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.limitedUIConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.liveOpsWebEventsConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.lootBoxesTooltipConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.mapbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.pbhConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.peripheryRoutingConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.personalReservesConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.playLimitsConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.preModerationConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.prestigeConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.prestigeMilestonesConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.productCatalog

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.rankedBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.recertificationFormState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.referralProgramConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.regionals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.rewardBookId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.roaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.shop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.spgRedesignFeatures

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.squadPremiumBonus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.steamShadeConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.stronghold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.telecomConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.tournament

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.uiLogging

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.unitAssemblerConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.vehiclePostProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.w2gtConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.wgcg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.wgnp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.ServerSettings.winbackConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.ServerSettings.xppToConvert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.SettingsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "afk", 
    "enabled", 
    "entryPoint", 
    "eventName", 
    "hideGameLoadingTimeout", 
    "joinToQueueFromLogin", 
    "modeSelectorCardColumn", 
    "modeSelectorCardPriority", 
    "newbieAdvertisingEnabled", 
    "newbieBannerEnabled", 
    "parallaxEnabled", 
    "waitTimeQueue"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.game_control.story_mode_controller.StoryModeNameFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "gui.battle_control.arena_info.player_format.PlayerFullNameFormatter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.StoryModeNameFormatter.format

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeNameFormatter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.StoryModeOverrideData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_storyModeCtrl", 
    "checkCondition"
  ], 
  "bases": [
    "gui.Scaleform.framework.view_overrider.OverrideData"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.StoryModeOverrideData.checkCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_controller.StoryModeOverrideData"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.UseStoryModeFading

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_fadeManager"
  ], 
  "bases": [
    "gui.impl.common.fade_manager.UseFading"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.eventEntryPointValidator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.game_control.story_mode_controller.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Logging and Diagnostics

### story_mode.gui.game_control.story_mode_controller.getMissionNewSeenId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.game_control.story_mode_controller.isMissionCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (progress, missionModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.game_control.story_mode_controller.isPlayerAccount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.isTaskCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (progress, missionId, taskId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.newbieEntryPointValidator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.prbDispatcherProperty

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.prbEntityProperty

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

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.setMissionNewSeenId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (missionId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.game_control.story_mode_controller.showNewbieAdvertisingWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.game_control.story_mode_controller.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_controller.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

## Relationships

- story_mode.gui.game_control.story_mode_controller.IStatisticsCollector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.IStatisticsCollector - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.needCollectSystemData (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStatisticsCollector - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.reset (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStatisticsCollector - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.getStatistics (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStatisticsCollector - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.stop (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStatisticsCollector - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.update (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IStatisticsCollector - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.getSessionData (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStatisticsCollector - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.fini (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStatisticsCollector - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.start (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStatisticsCollector - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.init (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStatisticsCollector - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStatisticsCollector - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.noteLastArenaData (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStatisticsCollector - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStatisticsCollector.needCollectSessionData (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.prbEntityProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.MissionsModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.MissionsModel - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.MissionsModel.isEventEnabled (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.MissionsModel - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.MissionsModel.isEvent (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.MissionsModel - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.MissionsModel.filter (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.MissionsModel - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.MissionsModel.onboardingLastMissionId (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.MissionsModel - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.MissionsModel.getMission (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.MissionsModel - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.MissionsModel.isOnboarding (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.prbDispatcherProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller - **IMPORTS** -> WWISE (Runtime module namespace reference)
- story_mode.gui.game_control.story_mode_controller.OnceOnlyHints - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller - **IMPORTS** -> gui.app_loader (Runtime module namespace reference)
- story_mode.gui.game_control.story_mode_controller.BattleMetricsLogger - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.BattleMetricsLogger - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.BattleMetricsLogger.log (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.BattleMetricsLogger - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.BattleMetricsLogger.initialize (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.SettingsModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.StoryModeNameFormatter - **INHERITS** -> gui.battle_control.arena_info.player_format.PlayerFullNameFormatter (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.StoryModeNameFormatter - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeNameFormatter.format (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.PREBATTLE_ACTION_NAME - **INHERITS** -> gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.PREBATTLE_ACTION_NAME - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.PREBATTLE_ACTION_NAME - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.PREBATTLE_ACTION_NAME._const_type (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeOverrideData - **INHERITS** -> gui.Scaleform.framework.view_overrider.OverrideData (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.StoryModeOverrideData - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeOverrideData.checkCondition (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.OverrideData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.OverrideData - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.OverrideData.loadParams (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.OverrideData - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.OverrideData.prepareAdditionalParams (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.OverrideData - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.OverrideData.args (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.OverrideData - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.OverrideData.checkCondition (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.OverrideData - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.OverrideData.kwargs (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.OverrideData - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.OverrideData.getFadeCtx (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.dynamic (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.battleCache (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.start (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.exit (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.stop (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.shared (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.invitations (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.getCtx (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- story_mode.gui.game_control.story_mode_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- story_mode.gui.game_control.story_mode_controller.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleResultsService.getResultsVO (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleResultsService.fini (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleResultsService.requestResults (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleResultsService.requestEmblem (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleResultsService.clear (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleResultsService.postResult (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleResultsService.init (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IBattleResultsService - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.UseStoryModeFading - **INHERITS** -> gui.impl.common.fade_manager.UseFading (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.PLAYER_TEAM_RESULT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.IWebController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IWebController.invalidate (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IWebController.addListener (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IWebController.getAccountProfile (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IWebController.requestUsers (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IWebController.getClanCommonData (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IWebController.stop (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IWebController.getClanDbID (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IWebController.isLoggedOn (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IWebController.fini (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IWebController.sendRequest (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IWebController.login (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IWebController.removeListener (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IWebController.getLimits (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IWebController.isAvailable (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IWebController.getClanDossier (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IWebController.resyncLogin (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IWebController.getWebRequester (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.IWebController.isStarted (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IWebController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IWebController.start (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IWebController.init (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IWebController.changeState (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IWebController.getStateID (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IWebController.onStateUpdated (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IWebController.getAccessTokenData (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IWebController.isEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IWebController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.shop (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isPlayerSubscriptionsEntrypointHidden (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getConfigModel (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.epicBattles (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isReferralProgramEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateReactiveCommunicationConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isLootBoxEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.bwHallOfFame (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.lootBoxesTooltipConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getBattlePassConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.battleMattersConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getDisabledPersonalMissions (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isAnonymizerEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.personalReservesConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateCollectionsConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isOffersEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getPetSystemConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.regionals (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isVehicleComparingEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isPremiumInPostBattleEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isHofEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateEventBattles (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateVehiclePostProgressionConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.liveOpsWebEventsConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isBattleBoostersEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.clanProfile (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateLiveOpsWebEventsConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isAutoSellCheckBoxEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateAdvancedAchievementsConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isMapsTrainingEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getSeniorityAwardsConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.prestigeMilestonesConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.epicMetaGame (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateExchangeRates (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isSkillComponentsEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.blueprintsConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isTournamentEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.giftSystemConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.winbackConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.preModerationConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateTournamentsConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateBlueprintsConvertSaleConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isPlayerSubscriptionsEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.abFeatureTestConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getAdditionalBonusConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateWgcg (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isLeaguesEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateEULA (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.eula (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updatePlayLimitsConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateMapbox (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.peripheryRoutingConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateABFeatureTestConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.steamShadeConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isDogTagInBattleEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateLimitedUIConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isFieldPostEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.challengesConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isCommandBattleEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateW2GTConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.frontline (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isPMBattleProgressEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.battleRoyale (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isDogTagCustomizationScreenEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isSandboxEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isStorageEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.exchangeRates (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isEpicBattleEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__getGlobalSetting (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateBattleMatters (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateShop (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isGlobalMapEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updatePreModerationConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.recertificationFormState (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getCustomizationQuestsConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getMarathonConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.update (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.xppToConvert (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.pbhConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateLootBoxesTooltipConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.vehiclePostProgression (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.roaming (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getAchievements20GeneralConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getCrystalRewardConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.playLimitsConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isLinkWithHoFEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isPersonalMissionsEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.limitedUIConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getPreferredMapsConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isElenEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.spgRedesignFeatures (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getDisabledPMOperations (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isTankmanRestoreEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getRandomMapsForDemonstrator (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updatePersonalReserves (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.referralProgramConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateEpic (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.ingameTournamentConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isTelecomRentalsEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isVehicleRestoreEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isWTREnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateBlueprints (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.uiLogging (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.set (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateProgressiveReward (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getPremiumXPBonus (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isEpicRandomAchievementsEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isSessionStatsEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.w2gtConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getTradeInConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getDogTagsConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getPremQuestsConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isLegacyModeSelectorEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.advancedAchievementsConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isPromoLoggingEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getSquadRestrictions (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getOptionalDevicesUsageConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isShopDataChangedInDiff (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getDailyQuestConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.mapbox (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.telecomConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isHangarGeneralChatEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateUILogging (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isDogTagInPostBattleEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getLootBoxesTooltipConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.wgcg (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getPremiumCreditsBonus (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.productCatalog (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isMentoringLicenseEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getClansConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isManualEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isDogTagComponentUnlockingEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isStrongholdsEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getPiggyBankConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isJunkCrewConversionEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.elenUpdateInterval (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isTrainingBattleEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getMiscGUISettings (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getLootBoxSystemConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isDogTagEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updatePeripheryRoutingConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.rewardBookId (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateSteamShadeConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.tournament (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.wgnp (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateReferralProgramConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isCustomizationEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateIngameTournamentConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isCrewBooksSaleEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.eventBattlesConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getLootBoxConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateGiftSystemConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isBlueprintDataChangedInDiff (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isBattleNotifierEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updatePreBattleHighlightsConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getEasyTankEquip (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getReactiveCommunicationConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getActiveTestConfirmationConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getProgressiveRewardConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateRanked (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateWinbackConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getRandomBattleLevelsForDemonstrator (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.rankedBattles (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isTrophyDevicesEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isEpicRandomEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.prestigeConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateUnitAssemblerConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updatePrestigeMilestonesConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateSquadBonus (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getBlueprintsConvertSaleConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateLootBoxSystemConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isCrewBooksPurchaseEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getMagneticAutoAimConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isCollectorVehicleEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.eSportCurrentSeason (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateClanProfile (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateEasyTankEquipConfig (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateWgnp (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getSettings (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.squadPremiumBonus (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.getHeroVehicles (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isChatEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isDogTagsBattleMarkerEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isPhysicsSoundEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.stronghold (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.fileServer (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isNationChangeEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isEpicRandomMarkOfMasteryEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isLootBoxesEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateSeniorityAwards (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.clear (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings._ServerSettings__updateBattleRoyale (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isPreferredMapsEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.unitAssemblerConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.isEpicRandomMarksOnGunEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ServerSettings - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ServerSettings.collectionsConfig (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.MissionId - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.MissionId - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.MissionId._member_type_ (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.MissionModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.MissionModel - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.MissionModel.getBattlesToUnlock (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.MissionModel - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.MissionModel.getTasksReward (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.MissionModel - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.MissionModel.getMissionReward (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.MissionModel - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.MissionModel.isEvent (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.MissionModel - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.MissionModel.getUnlockedTasks (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.MissionModel - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.MissionModel.getSwitchVehicles (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.MissionModel - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.MissionModel.getLockReason (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.MissionModel - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.MissionModel.getTask (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.MissionModel - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.MissionModel.getTaskConditionValues (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **INHERITS** -> story_mode.skeletons.story_mode_controller.IStoryModeController (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__requestBattleResults (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__onLobbyAppInitialized (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.fini (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.onLobbyInited (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__onExitPrb (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.onPrbEntitySwitching (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__onPrbDispatcherCreated (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__closeExcessiveWindows (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.init (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController._selectRandomMode (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__chooseSelectedMissionsIds (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.StoryModeController._clientSettings (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__getMissionsWithUnlockMission (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.onDisconnected (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.StoryModeController._serverSettings (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__onSelectVehicleInHangar (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.settings (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__onEnterPrb (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__onAccountComponentsSynced (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__chooseEventSelectedMissionIds (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.onAvatarBecomePlayer (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController._isMissionDisabledByABGroup (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__onAvatarBecomeNonPlayer (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__progress (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.prbEntity (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__getMissionsByBattleCount (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__onClientUpdated (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__showBattleResults (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__getNotCompletedMissions (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.onPrbEntitySwitched (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__clear (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__handleChatMessage (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.prbDispatcher (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__chooseNewbieSelectedMissionIds (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__configModelUpdateHandler (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.missions (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__assignSelectedMission (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__unsuccessfulSwitchHandler (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.onKickedFromQueue (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController._StoryModeController__chooseLastUnlockedMissionIds (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.StoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.StoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- story_mode.gui.game_control.story_mode_controller.IUILoggingCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.IUILoggingCore - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IUILoggingCore.isFeatureEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IUILoggingCore - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IUILoggingCore.log (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IUILoggingCore - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IUILoggingCore.send (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IUILoggingCore - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IUILoggingCore.fini (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IUILoggingCore - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IUILoggingCore.start (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IUILoggingCore - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IUILoggingCore.init (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IUILoggingCore - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IUILoggingCore.ensureSession (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IUILoggingCore - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IUILoggingCore.logImmediately (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.IItemsCache - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.IItemsCache.waitForSync (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IItemsCache - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.IItemsCache.items (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IItemsCache - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IItemsCache - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IItemsCache.update (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IItemsCache - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IItemsCache.fini (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IItemsCache - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IItemsCache.init (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IItemsCache - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.update (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.clear (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.IGlobalListener - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IGlobalListener - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IGlobalListener - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IGlobalListener - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.VIEW_ALIAS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.VIEW_ALIAS - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.VIEW_ALIAS._const_type (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ISettingsCore.isReady (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ISettingsCore.applySetting (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ISettingsCore.fini (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ISettingsCore.packSettings (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ISettingsCore.clear (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ISettingsCore.init (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ISettingsCore.getSetting (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ISettingsCore.storages (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.ISettingsCore.options (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ISettingsCore.applySettings (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.ISettingsCore - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller - **IMPORTS** -> account_helpers.AccountSyncData (Runtime module namespace reference)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- story_mode.gui.game_control.story_mode_controller.MissionType - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.MissionType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.MissionType - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.MissionType._member_type_ (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller - **IMPORTS** -> Event (Runtime module namespace reference)
- story_mode.gui.game_control.story_mode_controller.SoundsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.SoundsController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.SoundsController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.SoundsController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.SoundsController.startMusicAndAmbience (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.SoundsController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.SoundsController._SoundsController__startSound (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.SoundsController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.SoundsController._startMusic (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.SoundsController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.SoundsController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.SoundsController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.SoundsController.stopMusicAndAmbience (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.SoundsController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.SoundsController.stopSound (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.SoundsController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.SoundsController._startAmbience (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.SoundsController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.SoundsController.setStateIfProvided (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- story_mode.gui.game_control.story_mode_controller.EventMissionSelector - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.EventMissionSelector - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.EventMissionSelector - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.EventMissionSelector._member_type_ (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- story_mode.gui.game_control.story_mode_controller.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IAppLoader.changeSpace (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IAppLoader.getWaitingWorker (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IAppLoader.createBattle (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IAppLoader.switchAccountEntity (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IAppLoader.attachCursor (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IAppLoader.getAppStateID (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IAppLoader.fini (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IAppLoader.createLobby (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IAppLoader.detachCursor (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IAppLoader.showLobby (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IAppLoader.getSpaceID (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IAppLoader.syncCursor (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IAppLoader.destroyLobby (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IAppLoader.getDefBattleApp (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IAppLoader.init (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IAppLoader.getApp (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IAppLoader.handleKey (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.IAppLoader.destroyBattle (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.RequestResultsContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_controller.RequestResultsContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.RequestResultsContext.needToShowImmediately (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.RequestResultsContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.RequestResultsContext.resetCache (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.RequestResultsContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.RequestResultsContext.getArenaUniqueID (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.RequestResultsContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.RequestResultsContext.getArenaBonusType (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_controller.RequestResultsContext - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_controller.RequestResultsContext.needToShowIfPosted (Runtime class dictionary)