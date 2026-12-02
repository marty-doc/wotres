# gui.shared.personality

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.personality
- **Objects:** 350
- **Updated:** 2026-12-02 11:17:08

## Objects

### gui.shared.personality

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/personality.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 120, 
  "attribute_names": [
    "BigWorld", 
    "CACHE_SYNC_REASON", 
    "EULADispatcher", 
    "EVENT_BUS_SCOPE", 
    "GUI_ITEM_TYPE", 
    "HANGAR_LOADING_STATE", 
    "HAS_DEV_RESOURCES", 
    "IAppLoader", 
    "IBattleResultsService", 
    "IBoostersStateProvider", 
    "IConnectionManager", 
    "IEventBoardController", 
    "IEventsCache", 
    "IGameStateTracker", 
    "IGameplayLogic", 
    "IGoodiesCache", 
    "IHangarSpace", 
    "IItemsCache", 
    "ILobbyContext", 
    "ILoginManager", 
    "IOffersDataProvider", 
    "IRaresCache", 
    "ISettingsCache", 
    "ISettingsCore", 
    "ISoundsController", 
    "IStatisticsCollector", 
    "IUILoggingCore", 
    "IWebController", 
    "InventoryOutfitValidator", 
    "InventoryTankmenValidator", 
    "InventoryVehiclesValidator", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "MENU", 
    "Milestones", 
    "ModsStatisticLogger", 
    "PlayerEventID", 
    "SYSTEM_MESSAGES", 
    "ServicesLocator", 
    "SoundGroups", 
    "SystemMessages", 
    "UsersInfoHelper", 
    "ValidationCodes", 
    "Waiting", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "crewBooksViewedCache", 
    "dependency", 
    "disableLobbyGUI", 
    "events", 
    "fini", 
    "future_async", 
    "g_blueprintGenerator", 
    "g_clanCache", 
    "g_clientUpdateManager", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_eventBus", 
    "g_guiResetters", 
    "g_paramsCache", 
    "g_playerEvents", 
    "g_prbLoader", 
    "g_wgncProvider", 
    "guiModsFini", 
    "guiModsInit", 
    "guiModsSendEvent", 
    "init", 
    "isPlayerAccount", 
    "logging", 
    "mods", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onAvatarBecomeNonPlayer", 
    "onAvatarBecomePlayer", 
    "onCenterIsLongDisconnected", 
    "onClientUpdate", 
    "onConnected", 
    "onDisconnected", 
    "onIGRTypeChanged", 
    "onKickedFromServer", 
    "onRecreateDevice", 
    "onScreenShotMade", 
    "onServerReplayEntering", 
    "onServerReplayExiting", 
    "onShopResync", 
    "onShopResyncStarted", 
    "partial", 
    "requesters", 
    "time", 
    "time_utils", 
    "typing", 
    "uniprof", 
    "weakref"
  ]
}

**Additional Topics:** User Interface

### gui.shared.personality.CACHE_SYNC_REASON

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

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.personality.EULADispatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_EULADispatcher__onEulaClosed", 
    "_EULADispatcher__readEULAFull", 
    "_EULADispatcher__readEULAShort", 
    "_EULADispatcher__saveVersionFile", 
    "_demoAccController", 
    "_populate", 
    "_steamRegistrationCtrl", 
    "fini", 
    "lobbyContext", 
    "onEULAClosed", 
    "processLicense", 
    "settingsCore"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

**Additional Topics:** User Interface

### gui.shared.personality.EULADispatcher._EULADispatcher__onEulaClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.EULADispatcher"
}

**Additional Topics:** User Interface

### gui.shared.personality.EULADispatcher._EULADispatcher__readEULAFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.EULADispatcher"
}

**Additional Topics:** User Interface

### gui.shared.personality.EULADispatcher._EULADispatcher__readEULAShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.EULADispatcher"
}

**Additional Topics:** User Interface

### gui.shared.personality.EULADispatcher._EULADispatcher__saveVersionFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.EULADispatcher"
}

**Additional Topics:** User Interface

### gui.shared.personality.EULADispatcher._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.EULADispatcher"
}

**Additional Topics:** User Interface

### gui.shared.personality.EULADispatcher.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.EULADispatcher"
}

**Additional Topics:** User Interface

### gui.shared.personality.EULADispatcher.onEULAClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.EULADispatcher"
}

**Additional Topics:** User Interface

### gui.shared.personality.EULADispatcher.processLicense

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.EULADispatcher"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.personality.EVENT_BUS_SCOPE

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

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.GUI_ITEM_TYPE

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

**Additional Topics:** User Interface

### gui.shared.personality.HANGAR_LOADING_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CONNECTED", 
    "COUNT", 
    "DISCONNECTED", 
    "FINISH_LOADING_SPACE", 
    "FINISH_LOADING_TUTORIAL", 
    "FINISH_LOADING_VEHICLE", 
    "HANGAR_READY", 
    "HANGAR_UI_READY", 
    "LOGIN", 
    "QUESTS_SYNC", 
    "SHOW_GUI", 
    "START_LOADING_SPACE", 
    "START_LOADING_TUTORIAL", 
    "START_LOADING_VEHICLE", 
    "TRAINING_UI_READY", 
    "USER_SERVER_SETTINGS_SYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.personality.HAS_DEV_RESOURCES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.shared.personality.IEventBoardController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "cleanEventsData", 
    "getEvents", 
    "getEventsSettingsData", 
    "getHangarFlag", 
    "getHangarFlagData", 
    "getLeaderboard", 
    "getMyEventsTopData", 
    "getMyLeaderboardInfo", 
    "getPlayerEventsData", 
    "getPlayerProgression", 
    "hasEvents", 
    "isElenQuestsStatusWrong", 
    "joinEvent", 
    "leaveEvent", 
    "updateHangarFlag"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.personality.IEventBoardController.cleanEventsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.personality.IEventBoardController.getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.personality.IEventBoardController.getEventsSettingsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### gui.shared.personality.IEventBoardController.getHangarFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.personality.IEventBoardController.getHangarFlagData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.personality.IEventBoardController.getLeaderboard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.personality.IEventBoardController.getMyEventsTopData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.personality.IEventBoardController.getMyLeaderboardInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.personality.IEventBoardController.getPlayerEventsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.personality.IEventBoardController.getPlayerProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### gui.shared.personality.IEventBoardController.hasEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.personality.IEventBoardController.isElenQuestsStatusWrong

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.personality.IEventBoardController.joinEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.personality.IEventBoardController.leaveEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.personality.IEventBoardController.updateHangarFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.personality.IEventsCache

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

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.personality.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.personality.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.personality.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.personality.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.personality.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.personality.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.personality.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.personality.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.personality.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.personality.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.personality.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.shared.personality.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.personality.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.personality.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.personality.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.personality.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.personality.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.personality.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.personality.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.personality.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.personality.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.personality.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.personality.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.personality.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.shared.personality.IGameStateTracker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "addController", 
    "onAccountShowGUI", 
    "removeController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.personality.IGameStateTracker.addController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGameStateTracker"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### gui.shared.personality.IGameStateTracker.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGameStateTracker"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.personality.IGameStateTracker.removeController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGameStateTracker"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### gui.shared.personality.IGameplayLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.personality.IGameplayLogic.addOneshotObserver

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.shared.personality.IGameplayLogic.addStateEnterBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGameplayLogic"
}

**Additional Topics:** User Interface

### gui.shared.personality.IGameplayLogic.addStateExitBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGameplayLogic"
}

**Additional Topics:** User Interface

### gui.shared.personality.IGameplayLogic.addStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.shared.personality.IGameplayLogic.goToLoginByDisconnectRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGameplayLogic"
}

**Additional Topics:** User Interface

### gui.shared.personality.IGameplayLogic.goToLoginByError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGameplayLogic"
}

**Additional Topics:** User Interface

### gui.shared.personality.IGameplayLogic.goToLoginByEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGameplayLogic"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IGameplayLogic.goToLoginByKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGameplayLogic"
}

**Additional Topics:** User Interface

### gui.shared.personality.IGameplayLogic.goToLoginByRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGameplayLogic"
}

**Additional Topics:** User Interface

### gui.shared.personality.IGameplayLogic.postStateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGameplayLogic"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.IGameplayLogic.quitFromGame

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGameplayLogic"
}

**Additional Topics:** User Interface

### gui.shared.personality.IGameplayLogic.removeStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.shared.personality.IGameplayLogic.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGameplayLogic"
}

**Additional Topics:** User Interface

### gui.shared.personality.IGameplayLogic.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGameplayLogic"
}

**Additional Topics:** User Interface

### gui.shared.personality.IGameplayLogic.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGameplayLogic"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.shared.personality.IGoodiesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IHangarSpace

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

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.personality.ILoginManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "addOnWgcErrorListener", 
    "checkWgcCouldRetry", 
    "clearPreferences", 
    "clearToken2Preference", 
    "fini", 
    "getAvailableSocialNetworks", 
    "getPreference", 
    "getWgcPublication", 
    "init", 
    "initiateLogin", 
    "initiateRelogin", 
    "initiateSocialLogin", 
    "isWgcSteam", 
    "onConnectionInitiated", 
    "onConnectionRejected", 
    "removeOnWgcErrorListener", 
    "servers", 
    "stopWgc", 
    "tryPrepareWGCLogin", 
    "tryWgcLogin", 
    "wgcAvailable", 
    "writePeripheryLifetime", 
    "writePreferences"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.personality.ILoginManager.addOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.ILoginManager.checkWgcCouldRetry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loginStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.personality.ILoginManager.clearPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.personality.ILoginManager.clearToken2Preference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.personality.ILoginManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.personality.ILoginManager.getAvailableSocialNetworks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ILoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.shared.personality.ILoginManager.getPreference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.personality.ILoginManager.getWgcPublication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.personality.ILoginManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.personality.ILoginManager.initiateLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.personality.ILoginManager.initiateRelogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token2, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.personality.ILoginManager.initiateSocialLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ILoginManager"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.personality.ILoginManager.isWgcSteam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.personality.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.personality.ILoginManager.removeOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.ILoginManager.servers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.personality.ILoginManager"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.personality.ILoginManager.stopWgc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.personality.ILoginManager.tryPrepareWGCLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.personality.ILoginManager.tryWgcLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.personality.ILoginManager.wgcAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.personality.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.personality.ILoginManager.writePeripheryLifetime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.personality.ILoginManager.writePreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.personality.IOffersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IOffersDataProvider"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Store and Purchases

### gui.shared.personality.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration, User Interface, Store and Purchases

### gui.shared.personality.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.personality.IOffersDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

### gui.shared.personality.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.personality.ISettingsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "clear", 
    "delSettings", 
    "fini", 
    "getSectionSettings", 
    "getSetting", 
    "getVersion", 
    "init", 
    "isSynced", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "setSectionSettings", 
    "setSettings", 
    "setVersion", 
    "settings", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISettingsCache"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCache.delSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISettingsCache"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISettingsCache"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCache.getSectionSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.shared.personality.ISettingsCache.getSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISettingsCache"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCache.getVersion

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISettingsCache"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISettingsCache"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCache.isSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISettingsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCache.setSectionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.shared.personality.ISettingsCache.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISettingsCache"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCache.setVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISettingsCache"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCache.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.personality.ISettingsCache"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISettingsCache"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.personality.ISettingsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.personality.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.personality.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.personality.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.personality.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.personality.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.personality.ISoundsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "disable", 
    "enable", 
    "fini", 
    "init", 
    "isEnabled", 
    "setEnvForSpace", 
    "start", 
    "stop", 
    "system"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface

### gui.shared.personality.ISoundsController.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISoundsController"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface

### gui.shared.personality.ISoundsController.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISoundsController"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface

### gui.shared.personality.ISoundsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISoundsController"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface

### gui.shared.personality.ISoundsController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISoundsController"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface

### gui.shared.personality.ISoundsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISoundsController"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface

### gui.shared.personality.ISoundsController.setEnvForSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID, newEnv)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISoundsController"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface

### gui.shared.personality.ISoundsController.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISoundsController"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface

### gui.shared.personality.ISoundsController.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ISoundsController"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface

### gui.shared.personality.ISoundsController.system

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.personality.ISoundsController"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Platform and System Integration

### gui.shared.personality.IStatisticsCollector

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

**Additional Topics:** Statistics and Analytics, User Interface

### gui.shared.personality.IStatisticsCollector.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, User Interface

### gui.shared.personality.IStatisticsCollector.getSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, User Interface

### gui.shared.personality.IStatisticsCollector.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, User Interface

### gui.shared.personality.IStatisticsCollector.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, User Interface

### gui.shared.personality.IStatisticsCollector.needCollectSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, User Interface

### gui.shared.personality.IStatisticsCollector.needCollectSystemData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, User Interface, Platform and System Integration

### gui.shared.personality.IStatisticsCollector.noteHangarLoadingState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, User Interface, Hangar and Garage

### gui.shared.personality.IStatisticsCollector.noteLastArenaData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, User Interface

### gui.shared.personality.IStatisticsCollector.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, User Interface

### gui.shared.personality.IStatisticsCollector.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, User Interface

### gui.shared.personality.IStatisticsCollector.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, User Interface

### gui.shared.personality.IStatisticsCollector.update

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.personality.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, User Interface

### gui.shared.personality.IUILoggingCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ensureSession", 
    "fini", 
    "init", 
    "isFeatureEnabled", 
    "log", 
    "logImmediately", 
    "send", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.personality.IUILoggingCore.ensureSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IUILoggingCore"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.personality.IUILoggingCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IUILoggingCore"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.personality.IUILoggingCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IUILoggingCore"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.personality.IUILoggingCore.isFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IUILoggingCore"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.personality.IUILoggingCore.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature, group, action, loglevel, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IUILoggingCore"
}

**Additional Topics:** Logging and Diagnostics, User Interface

### gui.shared.personality.IUILoggingCore.logImmediately

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature, group, action, loglevel, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IUILoggingCore"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.personality.IUILoggingCore.send

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IUILoggingCore"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.personality.IUILoggingCore.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IUILoggingCore"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.personality.IWebController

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

**Additional Topics:** Entities and Components, User Interface

### gui.shared.personality.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.personality.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.personality.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface

### gui.shared.personality.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.personality.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.personality.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.personality.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface

### gui.shared.personality.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface

### gui.shared.personality.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface

### gui.shared.personality.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.personality.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.personality.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.shared.personality.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.personality.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Security and Validation

### gui.shared.personality.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.personality.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.personality.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.personality.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.personality.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.personality.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.personality.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.personality.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.personality.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.shared.personality.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### gui.shared.personality.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.shared.personality.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.personality.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.personality.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface

### gui.shared.personality.InventoryOutfitValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_InventoryOutfitValidator__validateInventoryOutfit", 
    "_getHandlers"
  ], 
  "bases": [
    "account_helpers.account_validator.AccountValidator"
  ]
}

**Additional Topics:** User Interface

### gui.shared.personality.InventoryOutfitValidator._InventoryOutfitValidator__validateInventoryOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.InventoryOutfitValidator"
}

**Additional Topics:** User Interface, Security and Validation

### gui.shared.personality.InventoryOutfitValidator._getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.InventoryOutfitValidator"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.InventoryTankmenValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_InventoryTankmenValidator__validateInventoryTankmen", 
    "_getHandlers"
  ], 
  "bases": [
    "account_helpers.account_validator.AccountValidator"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.personality.InventoryTankmenValidator._InventoryTankmenValidator__validateInventoryTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.InventoryTankmenValidator"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.shared.personality.InventoryTankmenValidator._getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.InventoryTankmenValidator"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.personality.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.personality.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.personality.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.personality.Milestones

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "CLIENT_LOADING", 
    "CONNECTION", 
    "DISCOUNTS", 
    "DOSSIER", 
    "ENTER", 
    "HANGAR_READY", 
    "HANGAR_SPACE", 
    "HANGAR_SPACE_VEHICLE", 
    "HANGAR_UI_READY", 
    "INVENTORY", 
    "LOAD_CONTENT", 
    "ONBOARDING_ENQUEUED", 
    "PLAYER_DATA", 
    "RECYCLE_BIN", 
    "SAVING_PDC", 
    "SHOP", 
    "SYNCHRONIZE", 
    "UPDATE_VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "gui.game_loading.resources.consts.EnumWithValues"
  ]
}

**Additional Topics:** User Interface

### gui.shared.personality.Milestones._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.Milestones"
}

**Additional Topics:** User Interface

### gui.shared.personality.PlayerEventID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ACCOUNT_BECOME_NON_PLAYER", 
    "ACCOUNT_BECOME_PLAYER", 
    "ACCOUNT_SHOW_GUI", 
    "AVATAR_ARENA_INFO", 
    "AVATAR_ARENA_LOADED", 
    "AVATAR_ARENA_LOADING", 
    "AVATAR_BECOME_NON_PLAYER", 
    "AVATAR_BECOME_PLAYER", 
    "AVATAR_SHOW_GUI", 
    "BATTLE_START", 
    "NON_PLAYER_BECOME_PLAYER", 
    "PREBATTLE_HIGHLIGHTS_START", 
    "PREBATTLE_START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.SYSTEM_MESSAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1494, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "ACHIEVEMENTS_SERVER_ERROR", 
    "ACTIONACHIEVEMENTS_TITLE", 
    "ACTIONACHIEVEMENT_TITLE", 
    "ADD_TANKMAN_SKILLS_SERVER_ERROR", 
    "ADD_TANKMAN_SKILLS_SUCCESS", 
    "ADD_TANKMAN_SKILL_INVALID_VEHICLE", 
    "ADD_TANKMAN_SKILL_SERVER_ERROR", 
    "ADD_TANKMAN_SKILL_SUCCESS", 
    "ADD_TANKMAN_SKILL_VEHICLE_LOCKED", 
    "ADD_TANKMAN_SKILL_VEHICLE_NEED_REPAIR", 
    "ALL_ENUM", 
    "ANOTHER_PERIPHERY", 
    "ARENA_START_ERRORS_JOIN_ACCOUNT_LOCK", 
    "ARENA_START_ERRORS_JOIN_CANNOT_CREATE", 
    "ARENA_START_ERRORS_JOIN_COOLDOWN", 
    "ARENA_START_ERRORS_JOIN_EVENT_DISABLED", 
    "ARENA_START_ERRORS_JOIN_NOT_FOUND", 
    "ARENA_START_ERRORS_JOIN_NO_READYVEHICLE", 
    "ARENA_START_ERRORS_JOIN_NO_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_PRIVACY", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FAILURE", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FULL", 
    "ARENA_START_ERRORS_JOIN_TEAM_IS_FULL", 
    "ARENA_START_ERRORS_JOIN_TIME_OUT", 
    "ARENA_START_ERRORS_JOIN_WRONG_ACCOUNT_TYPE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARENA_STATE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARGS", 
    "ARENA_START_ERRORS_JOIN_WRONG_BATTLE_ID", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_KNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_UNKNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE_LVL", 
    "ARENA_START_ERRORS_KICK_ARENA_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_AVATAR_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_BASEAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CELLAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CREATOR_LEFT", 
    "ARENA_START_ERRORS_KICK_FINISHED", 
    "ARENA_START_ERRORS_KICK_PLAYERKICK", 
    "ARENA_START_ERRORS_KICK_PREBATTLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_TIMEOUT", 
    "ARENA_START_ERRORS_KICK_UNKNOWN_FAILURE", 
    "ARENA_START_ERRORS_KICK_VEHICLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_PRB_KICK_TIMEOUT", 
    "ARTEFACT_APPLY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_APPLY_INVALID_VEHICLE", 
    "ARTEFACT_APPLY_MONEY_SUCCESS", 
    "ARTEFACT_APPLY_SERVER_ERROR", 
    "ARTEFACT_APPLY_SUCCESS", 
    "ARTEFACT_APPLY_VEHICLE_LOCKED", 
    "ARTEFACT_APPLY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_BUY_INVALID_MODULE", 
    "ARTEFACT_BUY_INVALID_VEHICLE", 
    "ARTEFACT_BUY_NOT_ENOUGH_CREDITS", 
    "ARTEFACT_BUY_NOT_ENOUGH_CRYSTAL", 
    "ARTEFACT_BUY_NOT_ENOUGH_EVENTCOIN", 
    "ARTEFACT_BUY_NOT_ENOUGH_GOLD", 
    "ARTEFACT_BUY_SERVER_ERROR", 
    "ARTEFACT_BUY_SERVER_ERROR_CENTERDOWN", 
    "ARTEFACT_BUY_SUCCESS", 
    "ARTEFACT_BUY_VEHICLE_LOCKED", 
    "ARTEFACT_BUY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_WALLET_NOT_AVAILABLE", 
    "ARTEFACT_DECONSTRUCTINGMULT_SUCCESS", 
    "ARTEFACT_DECONSTRUCTING_INVALID_MODULE", 
    "ARTEFACT_DECONSTRUCTING_SERVER_ERROR", 
    "ARTEFACT_DECONSTRUCTING_SUCCESS", 
    "ARTEFACT_DEMOUNT_ERROR_NOT_ENOUGH_RESOURCES", 
    "ARTEFACT_DESTROY_INVALID_VEHICLE", 
    "ARTEFACT_DESTROY_SERVER_ERROR", 
    "ARTEFACT_DESTROY_SUCCESS", 
    "ARTEFACT_DESTROY_VEHICLE_LOCKED", 
    "ARTEFACT_DESTROY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_DEMOUNT_KIT_SUCCESS", 
    "ARTEFACT_REMOVE_INCOMPATIBLEEQS", 
    "ARTEFACT_REMOVE_INVALID_VEHICLE", 
    "ARTEFACT_REMOVE_MONEY_SUCCESS", 
    "ARTEFACT_REMOVE_SERVER_ERROR", 
    "ARTEFACT_REMOVE_SUCCESS", 
    "ARTEFACT_REMOVE_VEHICLE_LOCKED", 
    "ARTEFACT_REMOVE_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_WOT_PLUS_SUCCESS", 
    "ARTEFACT_SELL_INVALID_MODULE", 
    "ARTEFACT_SELL_SERVER_ERROR", 
    "ARTEFACT_SELL_SUCCESS", 
    "ARTEFACT_UPGRADE_SERVER_ERROR", 
    "ARTEFACT_UPGRADE_SUCCESS", 
    "ARTEFACT_UPGRADE_SUCCESS_ANALOGWASDEMOUNTED", 
    "ARTEFACT_UPGRADE_VEHICLE_NEED_REPAIR", 
    "BADGES_SELECT_SERVER_ERROR", 
    "BADGES_SELECT_SERVER_ERROR_COOLDOWN", 
    "BATTLEABILITIES_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_NOT_ENOUGH_MONEY", 
    "BATTLEBOOSTERS_APPLY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_BUY_CREDITS_ERROR", 
    "BATTLEBOOSTER_BUY_CRYSTAL_ERROR", 
    "BATTLEBOOSTER_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "BATTLEBOOSTER_BUY_EVENTCOIN_ERROR", 
    "BATTLEBOOSTER_BUY_GOLD_ERROR", 
    "BATTLEBOOSTER_BUY_INVALID_MODULE", 
    "BATTLEBOOSTER_BUY_INVALID_VEHICLE", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CRYSTAL", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_EVENTCOIN", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BATTLEBOOSTER_BUY_SUCCESS", 
    "BATTLEBOOSTER_BUY_VEHICLE_LOCKED", 
    "BATTLEBOOSTER_BUY_VEHICLE_NEED_REPAIR", 
    "BATTLEBOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_SELL_SERVER_ERROR", 
    "BATTLEBOOSTER_SELL_SUCCESS", 
    "BATTLEPASSH_GAMEMODEENABLED_HEADER", 
    "BATTLEPASSH_SEASONEND_TEXT", 
    "BATTLEPASSH_SWITCH_DISABLE_BODY", 
    "BATTLEPASSH_SWITCH_DISABLE_TITLE", 
    "BATTLEPASSH_SWITCH_ENABLED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_TITLE", 
    "BATTLEPASSLEVELS_BUY_SERVER_ERROR", 
    "BATTLEPASS_ACTIVATECHAPTER_SUCCESS", 
    "BATTLEPASS_BUY_SERVER_ERROR", 
    "BATTLEPASS_EXTRAFINISH_BODY", 
    "BATTLEPASS_EXTRAFINISH_HEADER", 
    "BATTLEPASS_EXTRASTARTED_BODY", 
    "BATTLEPASS_EXTRASTARTED_HEADER", 
    "BATTLEPASS_EXTRAWILLENDSOON_BODY", 
    "BATTLEPASS_EXTRAWILLENDSOON_HEADER", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_22", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_27", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_37", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_43", 
    "BATTLEPASS_GAMEMODEENABLED_HEADER", 
    "BATTLEPASS_REWARDCHOICE_ERROR", 
    "BATTLEPASS_SEASONEND_TEXT", 
    "BATTLEPASS_SWITCHCHAPTER_ERROR", 
    "BATTLEPASS_SWITCHCHAPTER_REMINDER", 
    "BATTLEPASS_SWITCHCHAPTER_SUCCESS", 
    "BATTLEPASS_SWITCH_DISABLE_BATTLE_ROYALE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_RANKED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_RANKED_BODY", 
    "BATTLEPASS_SWITCH_PAUSE_BODY", 
    "BATTLEPASS_SWITCH_STARTED_BODY", 
    "BATTLEPASS_SWITCH_STARTED_TITLE", 
    "BATTLERESULTS_SHARING_SUCCESS", 
    "BATTLESESSION_ERROR_ADDOBSERVER", 
    "BATTLESESSION_ERROR_ADDPLAYER", 
    "BATTLESESSION_ERROR_INSUFFICIENTROLE", 
    "BATTLESESSION_ERROR_LIMITS", 
    "BATTLESESSION_KICKEDFROMQUEUE", 
    "BATTLESESSION_MEMBERJOINED", 
    "BATTLESESSION_MEMBERLEAVE", 
    "BATTLESESSION_MEMBERNOTREADY", 
    "BATTLESESSION_MEMBEROFFLINE", 
    "BATTLESESSION_MEMBERREADY", 
    "BATTLE_REQUEST_SEND_INVITES", 
    "BLUEPRINTS_CONVERSION_DISABLE", 
    "BLUEPRINTS_CONVERSION_ERROR", 
    "BLUEPRINTS_SWITCH_OFF", 
    "BLUEPRINTS_SWITCH_ON", 
    "BONUSES_BOOSTER_VALUE", 
    "BOOSTER_ACTIVATE_ALREADY_USED", 
    "BOOSTER_ACTIVATE_DISABLED", 
    "BOOSTER_ACTIVATE_EXCEPTION", 
    "BOOSTER_ACTIVATE_NO_BOOSTERS", 
    "BOOSTER_ACTIVATE_SERVER_ERROR", 
    "BOOSTER_ACTIVATE_SUCCESS", 
    "BOOSTER_ACTIVATE_WRONG_ARGS", 
    "BOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BOOSTER_BUY_SERVER_ERROR", 
    "BOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_BUY_SUCCESS", 
    "BOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BOOSTER_SELL_SERVER_ERROR", 
    "BOOSTER_SELL_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_SELL_SUCCESS", 
    "BUTTONS_GOTOPOLL", 
    "BUY_AND_EQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_EQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_EQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_EQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_EQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_EQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_AND_REEQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_REEQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_REEQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_SPACE", 
    "BUY_AND_REEQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_REEQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_REEQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_FREE_VEHICLE_LIMIT_ERROR", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_CREDITS", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_GOLD", 
    "BUY_TANKMEN_BERTHS_SERVER_ERROR", 
    "BUY_TANKMEN_BERTHS_SUCCESS", 
    "BUY_TANKMEN_BERTHS_WALLET_NOT_AVAILABLE", 
    "BUY_VEHICLE_SLOT_ERROR", 
    "BUY_VEHICLE_SLOT_ERROR2", 
    "CHALLENGES_ACTIVATE_SERVERERROR", 
    "CHALLENGES_ACTIVATE_SUCCESS_TEXT", 
    "CHALLENGES_ACTIVATE_SUCCESS_TITLE", 
    "CHALLENGES_CHALLENGEEND_BUTTON", 
    "CHALLENGES_CHALLENGEEND_TEXT", 
    "CHALLENGES_CHALLENGEEND_TITLE", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_HEADER", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_TEXT", 
    "CHALLENGES_FORMATTER_SPENT_CREDITS", 
    "CHALLENGES_FORMATTER_SPENT_CRYSTAL", 
    "CHALLENGES_FORMATTER_SPENT_GOLD", 
    "CHALLENGES_RESTART_FREE_TEXT", 
    "CHALLENGES_RESTART_FREE_TITLE", 
    "CHALLENGES_RESTART_PAID_TITLE", 
    "CHALLENGES_RESTART_SERVERERROR", 
    "CHALLENGES_SERVERERROR_COOLDOWN", 
    "CHALLENGES_SURRENDER_SERVERERROR", 
    "CHALLENGES_SURRENDER_SUCCESS_TEXT", 
    "CHANGE_TANKMAN_ROLE_FORBIDDEN", 
    "CHANGE_TANKMAN_ROLE_INVALID_ROLE", 
    "CHANGE_TANKMAN_ROLE_INVALID_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_CREDITS", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_GOLD", 
    "CHANGE_TANKMAN_ROLE_NO_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_SERVER_ERROR", 
    "CHANGE_TANKMAN_ROLE_SLOT_IS_TAKEN", 
    "CHANGE_TANKMAN_ROLE_WALLET_NOT_AVAILABLE", 
    "CHARGE_CREDITS_ERROR", 
    "CHARGE_CREDITS_ERROR_CREDITS", 
    "CHARGE_CREDITS_ERROR_GOLD", 
    "CHARGE_INVENTORY_ERROR", 
    "CHARGE_MONEY_SPENT", 
    "CHARGE_SERVER_ERROR", 
    "CHARGE_SERVER_ERROR_SAVE", 
    "CHARGE_SUCCESS", 
    "CHARGE_SUCCESS_SAVE", 
    "CHECKOUT_ERROR", 
    "CLANS_ISCLANPROFILEDISABLED", 
    "CLANS_NOTIFICATIONS_ACCEPT", 
    "CLANS_NOTIFICATIONS_ALREADYINVITESENT", 
    "CLANS_NOTIFICATIONS_DECLINE", 
    "CLANS_NOTIFICATIONS_FROM", 
    "CLANS_NOTIFICATIONS_INFO", 
    "CLANS_NOTIFICATIONS_INVITE", 
    "CLANS_NOTIFICATIONS_INVITEACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITEDECLINED", 
    "CLANS_NOTIFICATIONS_INVITES", 
    "CLANS_NOTIFICATIONS_INVITESENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESENT", 
    "CLANS_NOTIFICATIONS_INVITESSENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESSENT", 
    "CLANS_NOTIFICATIONS_INVITES_TURNOFF", 
    "CLANS_NOTIFICATIONS_INVITES_WATCHINVITES", 
    "CLANS_NOTIFICATIONS_INVITE_ACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITE_DECLINED", 
    "CLANS_NOTIFICATIONS_INVITE_EXPIRED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPACCEPTED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPDECLINED", 
    "CLANS_NOTIFICATIONS_REQUEST", 
    "CLANS_NOTIFICATIONS_REQUESTS", 
    "CLANS_NOTIFICATIONS_REQUESTSENT", 
    "CLANS_NOTIFICATIONS_REQUESTS_WATCHREQUESTS", 
    "CLANS_NOTIFICATIONS_REQUEST_ACCEPTED", 
    "CLANS_NOTIFICATIONS_REQUEST_DECLINED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_ALREADY_INVITED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_COOLDOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_UNKNOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_BANNED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_IN_CLAN_ALREADY", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_NOT_IN_CLAN", 
    "CLANS_REQUEST_ERRORS_APPLICATION_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_APPLICATION_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_BAD_REQUEST", 
    "CLANS_REQUEST_ERRORS_CANT_SEND_INVITES", 
    "CLANS_REQUEST_ERRORS_CLAN_CONSCRIPTION_CLOSED", 
    "CLANS_REQUEST_ERRORS_CLAN_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_CLAN_HAS_NOT_FREE_SPACE", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_DISBANDED", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_FULL", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_DEFAULT", 
    "CLANS_REQUEST_ERRORS_EXPORTER_ERROR_WAS_OCCURRED", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN_ACCOUNT_TYPE", 
    "CLANS_REQUEST_ERRORS_GLOBAL_MAP_ERROR_WAS_OCCURRED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.personality.SYSTEM_MESSAGES.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.SYSTEM_MESSAGES"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.personality.SYSTEM_MESSAGES.getRankedNotificationBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, extra, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.SYSTEM_MESSAGES"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Social Features and Communication

### gui.shared.personality.SYSTEM_MESSAGES.getWalletStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.SYSTEM_MESSAGES"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.personality.SYSTEM_MESSAGES.prebattle_request_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.SYSTEM_MESSAGES"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.personality.SYSTEM_MESSAGES.unit_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.SYSTEM_MESSAGES"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.personality.SYSTEM_MESSAGES.unit_notification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.SYSTEM_MESSAGES"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### gui.shared.personality.SYSTEM_MESSAGES.unit_notification_divisiontype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.SYSTEM_MESSAGES"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### gui.shared.personality.SYSTEM_MESSAGES.unit_warnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.SYSTEM_MESSAGES"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Platform and System Integration

### gui.shared.personality.SYSTEM_MESSAGES.unitbrowser_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.SYSTEM_MESSAGES"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.personality.ServicesLocator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "appLoader", 
    "battleResults", 
    "boosterStateProvider", 
    "clear", 
    "connectionMgr", 
    "eventsCache", 
    "eventsController", 
    "gameState", 
    "gameplay", 
    "goodiesCache", 
    "hangarSpace", 
    "itemsCache", 
    "lobbyContext", 
    "loginManager", 
    "offersProvider", 
    "onDisconnected", 
    "rareAchievesCache", 
    "settingsCache", 
    "settingsCore", 
    "soundCtrl", 
    "statsCollector", 
    "uiLoggingCore", 
    "webCtrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.personality.ServicesLocator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ServicesLocator"
}

**Additional Topics:** User Interface

### gui.shared.personality.ServicesLocator.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.ServicesLocator"
}

**Additional Topics:** User Interface

### gui.shared.personality.UsersInfoHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_rqCtrl", 
    "buildGuiUserData", 
    "clear", 
    "fini", 
    "getContact", 
    "getGuiUserData", 
    "getGuiUserDataWithStatus", 
    "getGuiUserName", 
    "getGuiUserRating", 
    "getUserClanAbbrev", 
    "getUserName", 
    "getUserRating", 
    "getUserRegionCode", 
    "getUserTags", 
    "lobbyContext", 
    "onUserClanAbbrevsReceived", 
    "onUserNamesReceived", 
    "onUserRatingsReceived", 
    "proto", 
    "syncUsersInfo", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.personality.UsersInfoHelper.buildGuiUserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.personality.UsersInfoHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.personality.UsersInfoHelper.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.personality.UsersInfoHelper.getContact

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.UsersInfoHelper"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.personality.UsersInfoHelper.getGuiUserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.personality.UsersInfoHelper.getGuiUserDataWithStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.personality.UsersInfoHelper.getGuiUserName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.personality.UsersInfoHelper.getGuiUserRating

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.personality.UsersInfoHelper.getUserClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.UsersInfoHelper"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.shared.personality.UsersInfoHelper.getUserName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.personality.UsersInfoHelper.getUserRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.personality.UsersInfoHelper.getUserRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.personality.UsersInfoHelper.getUserTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, igrType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.personality.UsersInfoHelper.onUserClanAbbrevsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, abbrevs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.UsersInfoHelper"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.shared.personality.UsersInfoHelper.onUserNamesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.personality.UsersInfoHelper.onUserRatingsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ratings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.UsersInfoHelper"
}

**Additional Topics:** User Interface

### gui.shared.personality.UsersInfoHelper.syncUsersInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.UsersInfoHelper"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.personality.ValidationCodes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CHASSIS_MISMATCH", 
    "ENGINE_MISMATCH", 
    "EQ_MISMATCH", 
    "FUEL_TANK_MISMATCH", 
    "GUN_MISMATCH", 
    "OK", 
    "OPT_DEV_MISMATCH", 
    "OUTFIT_MISMATCH", 
    "RADIO_MISMATCH", 
    "SHELL_MISMATCH", 
    "TANKMEN_MISMATCH", 
    "TURRET_MISMATCH", 
    "UNLOCKS_MISMATCH", 
    "VEHICLE_CREW_MISMATCH", 
    "VEHICLE_MISMATCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Security and Validation

### gui.shared.personality.Waiting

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

**Additional Topics:** User Interface

### gui.shared.personality.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.personality.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.Waiting"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.shared.personality.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.personality.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.personality.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.personality.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.personality.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.personality.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.personality.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.personality.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.personality.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.personality.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.personality.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.personality.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.personality.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.personality.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.personality.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.personality._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.personality.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.personality.crewBooksViewedCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Crew and Skills

### gui.shared.personality.disableLobbyGUI

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.personality.fini

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.personality.g_blueprintGenerator

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "_BlueprintGenerator__pendingCompound", 
      "type": "__builtin__.set"
    }, 
    {
      "name": "_BlueprintGenerator__cachedCompound", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_BlueprintGenerator__layouts", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_BlueprintGenerator__inProgress", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "helpers.blueprint_generator.BlueprintGenerator"
}

**Additional Topics:** User Interface

### gui.shared.personality.g_clanCache

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onSyncStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanDescription", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__providers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClanCache__waitForSync", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onSyncCompleted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanMotto", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__clanMembersLen", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.shared.personality.g_clientUpdateManager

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

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.personality.g_currentVehicle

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.personality.guiModsInit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.personality.guiModsSendEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.personality.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.personality.onAccountBecomePlayer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.personality.onAccountShowGUI

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.personality.onAvatarBecomeNonPlayer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.personality.onAvatarBecomePlayer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.personality.onClientUpdate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.personality.onConnected

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.personality.onDisconnected

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.personality.onRecreateDevice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.personality.onServerReplayEntering

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Replays and Battle Recording

### gui.shared.personality.onServerReplayExiting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Replays and Battle Recording

### gui.shared.personality.onShopResync

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

### gui.shared.personality.onShopResyncStarted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

### gui.shared.personality.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.personality.ILoginManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality.ILoginManager - **DECLARES_METHOD** -> gui.shared.personality.ILoginManager.writePreferences (Runtime class dictionary)
- gui.shared.personality.ILoginManager - **DECLARES_METHOD** -> gui.shared.personality.ILoginManager.getWgcPublication (Runtime class dictionary)
- gui.shared.personality.ILoginManager - **DECLARES_METHOD** -> gui.shared.personality.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- gui.shared.personality.ILoginManager - **DECLARES_METHOD** -> gui.shared.personality.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- gui.shared.personality.ILoginManager - **DECLARES_PROPERTY** -> gui.shared.personality.ILoginManager.servers (Runtime property descriptor)
- gui.shared.personality.ILoginManager - **DECLARES_METHOD** -> gui.shared.personality.ILoginManager.fini (Runtime class dictionary)
- gui.shared.personality.ILoginManager - **DECLARES_METHOD** -> gui.shared.personality.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- gui.shared.personality.ILoginManager - **DECLARES_PROPERTY** -> gui.shared.personality.ILoginManager.isWgcSteam (Runtime property descriptor)
- gui.shared.personality.ILoginManager - **DECLARES_METHOD** -> gui.shared.personality.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- gui.shared.personality.ILoginManager - **DECLARES_METHOD** -> gui.shared.personality.ILoginManager.tryWgcLogin (Runtime class dictionary)
- gui.shared.personality.ILoginManager - **DECLARES_METHOD** -> gui.shared.personality.ILoginManager.clearToken2Preference (Runtime class dictionary)
- gui.shared.personality.ILoginManager - **DECLARES_PROPERTY** -> gui.shared.personality.ILoginManager.wgcAvailable (Runtime property descriptor)
- gui.shared.personality.ILoginManager - **DECLARES_METHOD** -> gui.shared.personality.ILoginManager.clearPreferences (Runtime class dictionary)
- gui.shared.personality.ILoginManager - **DECLARES_METHOD** -> gui.shared.personality.ILoginManager.initiateRelogin (Runtime class dictionary)
- gui.shared.personality.ILoginManager - **DECLARES_METHOD** -> gui.shared.personality.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- gui.shared.personality.ILoginManager - **DECLARES_METHOD** -> gui.shared.personality.ILoginManager.init (Runtime class dictionary)
- gui.shared.personality.ILoginManager - **DECLARES_METHOD** -> gui.shared.personality.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.shared.personality.ILoginManager - **DECLARES_METHOD** -> gui.shared.personality.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- gui.shared.personality.ILoginManager - **DECLARES_METHOD** -> gui.shared.personality.ILoginManager.stopWgc (Runtime class dictionary)
- gui.shared.personality.ILoginManager - **DECLARES_METHOD** -> gui.shared.personality.ILoginManager.getPreference (Runtime class dictionary)
- gui.shared.personality.ILoginManager - **DECLARES_METHOD** -> gui.shared.personality.ILoginManager.initiateLogin (Runtime class dictionary)
- gui.shared.personality.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality.ServicesLocator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality.ServicesLocator - **DECLARES_METHOD** -> gui.shared.personality.ServicesLocator.onDisconnected (Runtime class dictionary)
- gui.shared.personality.ServicesLocator - **DECLARES_METHOD** -> gui.shared.personality.ServicesLocator.clear (Runtime class dictionary)
- gui.shared.personality - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.shared.personality.ISettingsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality.ISettingsCache - **DECLARES_METHOD** -> gui.shared.personality.ISettingsCache.setSettings (Runtime class dictionary)
- gui.shared.personality.ISettingsCache - **DECLARES_METHOD** -> gui.shared.personality.ISettingsCache.update (Runtime class dictionary)
- gui.shared.personality.ISettingsCache - **DECLARES_METHOD** -> gui.shared.personality.ISettingsCache.fini (Runtime class dictionary)
- gui.shared.personality.ISettingsCache - **DECLARES_METHOD** -> gui.shared.personality.ISettingsCache.getVersion (Runtime class dictionary)
- gui.shared.personality.ISettingsCache - **DECLARES_METHOD** -> gui.shared.personality.ISettingsCache.setVersion (Runtime class dictionary)
- gui.shared.personality.ISettingsCache - **DECLARES_PROPERTY** -> gui.shared.personality.ISettingsCache.waitForSync (Runtime property descriptor)
- gui.shared.personality.ISettingsCache - **DECLARES_PROPERTY** -> gui.shared.personality.ISettingsCache.settings (Runtime property descriptor)
- gui.shared.personality.ISettingsCache - **DECLARES_METHOD** -> gui.shared.personality.ISettingsCache.clear (Runtime class dictionary)
- gui.shared.personality.ISettingsCache - **DECLARES_METHOD** -> gui.shared.personality.ISettingsCache.setSectionSettings (Runtime class dictionary)
- gui.shared.personality.ISettingsCache - **DECLARES_METHOD** -> gui.shared.personality.ISettingsCache.getSetting (Runtime class dictionary)
- gui.shared.personality.ISettingsCache - **DECLARES_METHOD** -> gui.shared.personality.ISettingsCache.isSynced (Runtime class dictionary)
- gui.shared.personality.ISettingsCache - **DECLARES_METHOD** -> gui.shared.personality.ISettingsCache.getSectionSettings (Runtime class dictionary)
- gui.shared.personality.ISettingsCache - **DECLARES_METHOD** -> gui.shared.personality.ISettingsCache.init (Runtime class dictionary)
- gui.shared.personality.ISettingsCache - **DECLARES_METHOD** -> gui.shared.personality.ISettingsCache.delSettings (Runtime class dictionary)
- gui.shared.personality - **EXPOSES_RUNTIME_INSTANCE** -> gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- gui.shared.personality.SYSTEM_MESSAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.personality.SYSTEM_MESSAGES.all (Runtime class dictionary)
- gui.shared.personality.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.personality.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- gui.shared.personality.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.personality.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- gui.shared.personality.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.personality.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- gui.shared.personality.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.personality.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- gui.shared.personality.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.personality.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- gui.shared.personality.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.personality.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- gui.shared.personality.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.personality.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- gui.shared.personality.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.personality.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.personality.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getGroups (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.personality.IEventsCache.prefetcher (Runtime property descriptor)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.fini (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.personality.IEventsCache.questsProgress (Runtime property descriptor)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getCompensation (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.personality.IEventsCache.isStarted (Runtime property descriptor)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.start (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getQuests (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.personality.IEventsCache.waitForSync (Runtime property descriptor)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.stop (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.init (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.clear (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getRentAction (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getEvents (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getActions (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.update (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getItemAction (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.shared.personality.IEventsCache - **DECLARES_METHOD** -> gui.shared.personality.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.shared.personality.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.shared.personality.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.personality.IGoodiesCache.fini (Runtime class dictionary)
- gui.shared.personality.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.personality.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.shared.personality.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.personality.IGoodiesCache.clear (Runtime class dictionary)
- gui.shared.personality.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.personality.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.shared.personality.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.personality.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.shared.personality.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.personality.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.shared.personality.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.personality.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.shared.personality.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.personality.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.shared.personality.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.personality.IGoodiesCache.init (Runtime class dictionary)
- gui.shared.personality.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.personality.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.shared.personality.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.personality.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.shared.personality.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.personality.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.shared.personality.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.personality.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.shared.personality.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.personality.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.shared.personality.ISoundsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality.ISoundsController - **DECLARES_METHOD** -> gui.shared.personality.ISoundsController.setEnvForSpace (Runtime class dictionary)
- gui.shared.personality.ISoundsController - **DECLARES_METHOD** -> gui.shared.personality.ISoundsController.enable (Runtime class dictionary)
- gui.shared.personality.ISoundsController - **DECLARES_METHOD** -> gui.shared.personality.ISoundsController.isEnabled (Runtime class dictionary)
- gui.shared.personality.ISoundsController - **DECLARES_METHOD** -> gui.shared.personality.ISoundsController.stop (Runtime class dictionary)
- gui.shared.personality.ISoundsController - **DECLARES_PROPERTY** -> gui.shared.personality.ISoundsController.system (Runtime property descriptor)
- gui.shared.personality.ISoundsController - **DECLARES_METHOD** -> gui.shared.personality.ISoundsController.fini (Runtime class dictionary)
- gui.shared.personality.ISoundsController - **DECLARES_METHOD** -> gui.shared.personality.ISoundsController.start (Runtime class dictionary)
- gui.shared.personality.ISoundsController - **DECLARES_METHOD** -> gui.shared.personality.ISoundsController.init (Runtime class dictionary)
- gui.shared.personality.ISoundsController - **DECLARES_METHOD** -> gui.shared.personality.ISoundsController.disable (Runtime class dictionary)
- gui.shared.personality - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.shared.personality.ValidationCodes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.personality.PlayerEventID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.shared.personality.Milestones - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.shared.personality.Milestones - **INHERITS** -> gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.shared.personality.Milestones - **DECLARES_METHOD** -> gui.shared.personality.Milestones._member_type_ (Runtime class dictionary)
- gui.shared.personality.HANGAR_LOADING_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality.IGameStateTracker - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.personality.IGameStateTracker - **DECLARES_METHOD** -> gui.shared.personality.IGameStateTracker.removeController (Runtime class dictionary)
- gui.shared.personality.IGameStateTracker - **DECLARES_METHOD** -> gui.shared.personality.IGameStateTracker.addController (Runtime class dictionary)
- gui.shared.personality.IGameStateTracker - **DECLARES_METHOD** -> gui.shared.personality.IGameStateTracker.onAccountShowGUI (Runtime class dictionary)
- gui.shared.personality - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.personality.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality.IWebController - **DECLARES_METHOD** -> gui.shared.personality.IWebController.invalidate (Runtime class dictionary)
- gui.shared.personality.IWebController - **DECLARES_METHOD** -> gui.shared.personality.IWebController.addListener (Runtime class dictionary)
- gui.shared.personality.IWebController - **DECLARES_METHOD** -> gui.shared.personality.IWebController.getAccountProfile (Runtime class dictionary)
- gui.shared.personality.IWebController - **DECLARES_METHOD** -> gui.shared.personality.IWebController.requestUsers (Runtime class dictionary)
- gui.shared.personality.IWebController - **DECLARES_METHOD** -> gui.shared.personality.IWebController.getClanCommonData (Runtime class dictionary)
- gui.shared.personality.IWebController - **DECLARES_METHOD** -> gui.shared.personality.IWebController.stop (Runtime class dictionary)
- gui.shared.personality.IWebController - **DECLARES_METHOD** -> gui.shared.personality.IWebController.getClanDbID (Runtime class dictionary)
- gui.shared.personality.IWebController - **DECLARES_METHOD** -> gui.shared.personality.IWebController.isLoggedOn (Runtime class dictionary)
- gui.shared.personality.IWebController - **DECLARES_METHOD** -> gui.shared.personality.IWebController.fini (Runtime class dictionary)
- gui.shared.personality.IWebController - **DECLARES_METHOD** -> gui.shared.personality.IWebController.sendRequest (Runtime class dictionary)
- gui.shared.personality.IWebController - **DECLARES_METHOD** -> gui.shared.personality.IWebController.login (Runtime class dictionary)
- gui.shared.personality.IWebController - **DECLARES_METHOD** -> gui.shared.personality.IWebController.removeListener (Runtime class dictionary)
- gui.shared.personality.IWebController - **DECLARES_METHOD** -> gui.shared.personality.IWebController.getLimits (Runtime class dictionary)
- gui.shared.personality.IWebController - **DECLARES_METHOD** -> gui.shared.personality.IWebController.isAvailable (Runtime class dictionary)
- gui.shared.personality.IWebController - **DECLARES_METHOD** -> gui.shared.personality.IWebController.getClanDossier (Runtime class dictionary)
- gui.shared.personality.IWebController - **DECLARES_METHOD** -> gui.shared.personality.IWebController.resyncLogin (Runtime class dictionary)
- gui.shared.personality.IWebController - **DECLARES_METHOD** -> gui.shared.personality.IWebController.getWebRequester (Runtime class dictionary)
- gui.shared.personality.IWebController - **DECLARES_PROPERTY** -> gui.shared.personality.IWebController.isStarted (Runtime property descriptor)
- gui.shared.personality.IWebController - **DECLARES_METHOD** -> gui.shared.personality.IWebController.start (Runtime class dictionary)
- gui.shared.personality.IWebController - **DECLARES_METHOD** -> gui.shared.personality.IWebController.init (Runtime class dictionary)
- gui.shared.personality.IWebController - **DECLARES_METHOD** -> gui.shared.personality.IWebController.changeState (Runtime class dictionary)
- gui.shared.personality.IWebController - **DECLARES_METHOD** -> gui.shared.personality.IWebController.getStateID (Runtime class dictionary)
- gui.shared.personality.IWebController - **DECLARES_METHOD** -> gui.shared.personality.IWebController.onStateUpdated (Runtime class dictionary)
- gui.shared.personality.IWebController - **DECLARES_METHOD** -> gui.shared.personality.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.shared.personality.IWebController - **DECLARES_METHOD** -> gui.shared.personality.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.shared.personality.IWebController - **DECLARES_METHOD** -> gui.shared.personality.IWebController.isEnabled (Runtime class dictionary)
- gui.shared.personality.IWebController - **DECLARES_METHOD** -> gui.shared.personality.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.shared.personality.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.personality.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.shared.personality.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.personality.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.shared.personality.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.personality.IOffersDataProvider.stop (Runtime class dictionary)
- gui.shared.personality.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.personality.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.shared.personality.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.personality.IOffersDataProvider.update (Runtime class dictionary)
- gui.shared.personality.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.personality.IOffersDataProvider.fini (Runtime class dictionary)
- gui.shared.personality.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.personality.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.shared.personality.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.personality.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.shared.personality.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.personality.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.shared.personality.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.personality.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.shared.personality.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.personality.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.shared.personality.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.personality.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.shared.personality.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.personality.IOffersDataProvider.init (Runtime class dictionary)
- gui.shared.personality.IOffersDataProvider - **DECLARES_PROPERTY** -> gui.shared.personality.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.shared.personality.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.personality.IOffersDataProvider.start (Runtime class dictionary)
- gui.shared.personality.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.personality.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.shared.personality.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.personality.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.shared.personality.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.personality.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.shared.personality.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.personality.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.shared.personality.IOffersDataProvider - **DECLARES_METHOD** -> gui.shared.personality.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.shared.personality.IUILoggingCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality.IUILoggingCore - **DECLARES_METHOD** -> gui.shared.personality.IUILoggingCore.isFeatureEnabled (Runtime class dictionary)
- gui.shared.personality.IUILoggingCore - **DECLARES_METHOD** -> gui.shared.personality.IUILoggingCore.log (Runtime class dictionary)
- gui.shared.personality.IUILoggingCore - **DECLARES_METHOD** -> gui.shared.personality.IUILoggingCore.send (Runtime class dictionary)
- gui.shared.personality.IUILoggingCore - **DECLARES_METHOD** -> gui.shared.personality.IUILoggingCore.fini (Runtime class dictionary)
- gui.shared.personality.IUILoggingCore - **DECLARES_METHOD** -> gui.shared.personality.IUILoggingCore.start (Runtime class dictionary)
- gui.shared.personality.IUILoggingCore - **DECLARES_METHOD** -> gui.shared.personality.IUILoggingCore.init (Runtime class dictionary)
- gui.shared.personality.IUILoggingCore - **DECLARES_METHOD** -> gui.shared.personality.IUILoggingCore.ensureSession (Runtime class dictionary)
- gui.shared.personality.IUILoggingCore - **DECLARES_METHOD** -> gui.shared.personality.IUILoggingCore.logImmediately (Runtime class dictionary)
- gui.shared.personality.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality - **IMPORTS** -> gui.shared.utils.requesters (Runtime module namespace reference)
- gui.shared.personality - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.shared.personality.EULADispatcher - **INHERITS** -> gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.shared.personality.EULADispatcher - **DECLARES_METHOD** -> gui.shared.personality.EULADispatcher._EULADispatcher__onEulaClosed (Runtime class dictionary)
- gui.shared.personality.EULADispatcher - **DECLARES_METHOD** -> gui.shared.personality.EULADispatcher.fini (Runtime class dictionary)
- gui.shared.personality.EULADispatcher - **DECLARES_METHOD** -> gui.shared.personality.EULADispatcher._EULADispatcher__readEULAFull (Runtime class dictionary)
- gui.shared.personality.EULADispatcher - **DECLARES_METHOD** -> gui.shared.personality.EULADispatcher._populate (Runtime class dictionary)
- gui.shared.personality.EULADispatcher - **DECLARES_METHOD** -> gui.shared.personality.EULADispatcher.onEULAClosed (Runtime class dictionary)
- gui.shared.personality.EULADispatcher - **DECLARES_METHOD** -> gui.shared.personality.EULADispatcher.processLicense (Runtime class dictionary)
- gui.shared.personality.EULADispatcher - **DECLARES_METHOD** -> gui.shared.personality.EULADispatcher._EULADispatcher__saveVersionFile (Runtime class dictionary)
- gui.shared.personality.EULADispatcher - **DECLARES_METHOD** -> gui.shared.personality.EULADispatcher._EULADispatcher__readEULAShort (Runtime class dictionary)
- gui.shared.personality - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.personality.IEventBoardController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality.IEventBoardController - **DECLARES_METHOD** -> gui.shared.personality.IEventBoardController.cleanEventsData (Runtime class dictionary)
- gui.shared.personality.IEventBoardController - **DECLARES_METHOD** -> gui.shared.personality.IEventBoardController.hasEvents (Runtime class dictionary)
- gui.shared.personality.IEventBoardController - **DECLARES_METHOD** -> gui.shared.personality.IEventBoardController.getMyLeaderboardInfo (Runtime class dictionary)
- gui.shared.personality.IEventBoardController - **DECLARES_METHOD** -> gui.shared.personality.IEventBoardController.joinEvent (Runtime class dictionary)
- gui.shared.personality.IEventBoardController - **DECLARES_METHOD** -> gui.shared.personality.IEventBoardController.getPlayerEventsData (Runtime class dictionary)
- gui.shared.personality.IEventBoardController - **DECLARES_METHOD** -> gui.shared.personality.IEventBoardController.getMyEventsTopData (Runtime class dictionary)
- gui.shared.personality.IEventBoardController - **DECLARES_METHOD** -> gui.shared.personality.IEventBoardController.getLeaderboard (Runtime class dictionary)
- gui.shared.personality.IEventBoardController - **DECLARES_METHOD** -> gui.shared.personality.IEventBoardController.updateHangarFlag (Runtime class dictionary)
- gui.shared.personality.IEventBoardController - **DECLARES_METHOD** -> gui.shared.personality.IEventBoardController.leaveEvent (Runtime class dictionary)
- gui.shared.personality.IEventBoardController - **DECLARES_METHOD** -> gui.shared.personality.IEventBoardController.getHangarFlagData (Runtime class dictionary)
- gui.shared.personality.IEventBoardController - **DECLARES_METHOD** -> gui.shared.personality.IEventBoardController.getEventsSettingsData (Runtime class dictionary)
- gui.shared.personality.IEventBoardController - **DECLARES_METHOD** -> gui.shared.personality.IEventBoardController.getPlayerProgression (Runtime class dictionary)
- gui.shared.personality.IEventBoardController - **DECLARES_METHOD** -> gui.shared.personality.IEventBoardController.getHangarFlag (Runtime class dictionary)
- gui.shared.personality.IEventBoardController - **DECLARES_METHOD** -> gui.shared.personality.IEventBoardController.isElenQuestsStatusWrong (Runtime class dictionary)
- gui.shared.personality.IEventBoardController - **DECLARES_METHOD** -> gui.shared.personality.IEventBoardController.getEvents (Runtime class dictionary)
- gui.shared.personality.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality.ISettingsCore - **DECLARES_METHOD** -> gui.shared.personality.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.shared.personality.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.personality.ISettingsCore.isReady (Runtime property descriptor)
- gui.shared.personality.ISettingsCore - **DECLARES_METHOD** -> gui.shared.personality.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.shared.personality.ISettingsCore - **DECLARES_METHOD** -> gui.shared.personality.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.shared.personality.ISettingsCore - **DECLARES_METHOD** -> gui.shared.personality.ISettingsCore.applySetting (Runtime class dictionary)
- gui.shared.personality.ISettingsCore - **DECLARES_METHOD** -> gui.shared.personality.ISettingsCore.fini (Runtime class dictionary)
- gui.shared.personality.ISettingsCore - **DECLARES_METHOD** -> gui.shared.personality.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.shared.personality.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.personality.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.shared.personality.ISettingsCore - **DECLARES_METHOD** -> gui.shared.personality.ISettingsCore.packSettings (Runtime class dictionary)
- gui.shared.personality.ISettingsCore - **DECLARES_METHOD** -> gui.shared.personality.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.shared.personality.ISettingsCore - **DECLARES_METHOD** -> gui.shared.personality.ISettingsCore.clear (Runtime class dictionary)
- gui.shared.personality.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.personality.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.shared.personality.ISettingsCore - **DECLARES_METHOD** -> gui.shared.personality.ISettingsCore.init (Runtime class dictionary)
- gui.shared.personality.ISettingsCore - **DECLARES_METHOD** -> gui.shared.personality.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.shared.personality.ISettingsCore - **DECLARES_METHOD** -> gui.shared.personality.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.shared.personality.ISettingsCore - **DECLARES_METHOD** -> gui.shared.personality.ISettingsCore.getSetting (Runtime class dictionary)
- gui.shared.personality.ISettingsCore - **DECLARES_METHOD** -> gui.shared.personality.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.shared.personality.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.personality.ISettingsCore.storages (Runtime property descriptor)
- gui.shared.personality.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.personality.ISettingsCore.options (Runtime property descriptor)
- gui.shared.personality.ISettingsCore - **DECLARES_METHOD** -> gui.shared.personality.ISettingsCore.applySettings (Runtime class dictionary)
- gui.shared.personality.ISettingsCore - **DECLARES_METHOD** -> gui.shared.personality.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.shared.personality.IGameplayLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.personality.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.shared.personality.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.personality.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.shared.personality.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.personality.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.shared.personality.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.personality.IGameplayLogic.stop (Runtime class dictionary)
- gui.shared.personality.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.personality.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.shared.personality.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.personality.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.shared.personality.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.personality.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.shared.personality.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.personality.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.shared.personality.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.personality.IGameplayLogic.tick (Runtime class dictionary)
- gui.shared.personality.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.personality.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.shared.personality.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.personality.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.shared.personality.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.personality.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.shared.personality.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.personality.IGameplayLogic.start (Runtime class dictionary)
- gui.shared.personality.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.personality.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.shared.personality.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.personality.IGameplayLogic.addStateObserver (Runtime class dictionary)
- gui.shared.personality.InventoryOutfitValidator - **INHERITS** -> account_helpers.account_validator.AccountValidator (Runtime class __bases__)
- gui.shared.personality.InventoryOutfitValidator - **DECLARES_METHOD** -> gui.shared.personality.InventoryOutfitValidator._InventoryOutfitValidator__validateInventoryOutfit (Runtime class dictionary)
- gui.shared.personality.InventoryOutfitValidator - **DECLARES_METHOD** -> gui.shared.personality.InventoryOutfitValidator._getHandlers (Runtime class dictionary)
- gui.shared.personality - **IMPORTS** -> gui.mods (Runtime module namespace reference)
- gui.shared.personality.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.personality - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.shared.personality.InventoryTankmenValidator - **INHERITS** -> account_helpers.account_validator.AccountValidator (Runtime class __bases__)
- gui.shared.personality.InventoryTankmenValidator - **DECLARES_METHOD** -> gui.shared.personality.InventoryTankmenValidator._getHandlers (Runtime class dictionary)
- gui.shared.personality.InventoryTankmenValidator - **DECLARES_METHOD** -> gui.shared.personality.InventoryTankmenValidator._InventoryTankmenValidator__validateInventoryTankmen (Runtime class dictionary)
- gui.shared.personality.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality.IStatisticsCollector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality.IStatisticsCollector - **DECLARES_METHOD** -> gui.shared.personality.IStatisticsCollector.needCollectSystemData (Runtime class dictionary)
- gui.shared.personality.IStatisticsCollector - **DECLARES_METHOD** -> gui.shared.personality.IStatisticsCollector.reset (Runtime class dictionary)
- gui.shared.personality.IStatisticsCollector - **DECLARES_METHOD** -> gui.shared.personality.IStatisticsCollector.getStatistics (Runtime class dictionary)
- gui.shared.personality.IStatisticsCollector - **DECLARES_METHOD** -> gui.shared.personality.IStatisticsCollector.stop (Runtime class dictionary)
- gui.shared.personality.IStatisticsCollector - **DECLARES_PROPERTY** -> gui.shared.personality.IStatisticsCollector.update (Runtime property descriptor)
- gui.shared.personality.IStatisticsCollector - **DECLARES_METHOD** -> gui.shared.personality.IStatisticsCollector.getSessionData (Runtime class dictionary)
- gui.shared.personality.IStatisticsCollector - **DECLARES_METHOD** -> gui.shared.personality.IStatisticsCollector.fini (Runtime class dictionary)
- gui.shared.personality.IStatisticsCollector - **DECLARES_METHOD** -> gui.shared.personality.IStatisticsCollector.start (Runtime class dictionary)
- gui.shared.personality.IStatisticsCollector - **DECLARES_METHOD** -> gui.shared.personality.IStatisticsCollector.init (Runtime class dictionary)
- gui.shared.personality.IStatisticsCollector - **DECLARES_METHOD** -> gui.shared.personality.IStatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- gui.shared.personality.IStatisticsCollector - **DECLARES_METHOD** -> gui.shared.personality.IStatisticsCollector.noteLastArenaData (Runtime class dictionary)
- gui.shared.personality.IStatisticsCollector - **DECLARES_METHOD** -> gui.shared.personality.IStatisticsCollector.needCollectSessionData (Runtime class dictionary)
- gui.shared.personality - **EXPOSES_RUNTIME_INSTANCE** -> helpers.blueprint_generator.BlueprintGenerator (Instance found in module global namespace)
- gui.shared.personality.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality.Waiting - **DECLARES_METHOD** -> gui.shared.personality.Waiting.cancelCallback (Runtime class dictionary)
- gui.shared.personality.Waiting - **DECLARES_METHOD** -> gui.shared.personality.Waiting.isOpened (Runtime class dictionary)
- gui.shared.personality.Waiting - **DECLARES_METHOD** -> gui.shared.personality.Waiting.rollback (Runtime class dictionary)
- gui.shared.personality.Waiting - **DECLARES_METHOD** -> gui.shared.personality.Waiting.show (Runtime class dictionary)
- gui.shared.personality.Waiting - **DECLARES_METHOD** -> gui.shared.personality.Waiting.isResumeLocked (Runtime class dictionary)
- gui.shared.personality.Waiting - **DECLARES_METHOD** -> gui.shared.personality.Waiting.snapshort (Runtime class dictionary)
- gui.shared.personality.Waiting - **DECLARES_METHOD** -> gui.shared.personality.Waiting.close (Runtime class dictionary)
- gui.shared.personality.Waiting - **DECLARES_METHOD** -> gui.shared.personality.Waiting.hide (Runtime class dictionary)
- gui.shared.personality.Waiting - **DECLARES_METHOD** -> gui.shared.personality.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.shared.personality.Waiting - **DECLARES_METHOD** -> gui.shared.personality.Waiting.resume (Runtime class dictionary)
- gui.shared.personality.Waiting - **DECLARES_METHOD** -> gui.shared.personality.Waiting.isSuspended (Runtime class dictionary)
- gui.shared.personality.Waiting - **DECLARES_METHOD** -> gui.shared.personality.Waiting.isVisible (Runtime class dictionary)
- gui.shared.personality.Waiting - **DECLARES_METHOD** -> gui.shared.personality.Waiting.suspend (Runtime class dictionary)
- gui.shared.personality.Waiting - **DECLARES_METHOD** -> gui.shared.personality.Waiting.getWaiting (Runtime class dictionary)
- gui.shared.personality.Waiting - **DECLARES_METHOD** -> gui.shared.personality.Waiting.getWaitingView (Runtime class dictionary)
- gui.shared.personality.Waiting - **DECLARES_METHOD** -> gui.shared.personality.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.shared.personality - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.personality - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.shared.personality - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.shared.personality - **IMPORTS** -> wg_async (Runtime module namespace reference)
- gui.shared.personality.UsersInfoHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.personality.UsersInfoHelper.onUserClanAbbrevsReceived (Runtime class dictionary)
- gui.shared.personality.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.personality.UsersInfoHelper.getGuiUserData (Runtime class dictionary)
- gui.shared.personality.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.personality.UsersInfoHelper.fini (Runtime class dictionary)
- gui.shared.personality.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.personality.UsersInfoHelper.getGuiUserName (Runtime class dictionary)
- gui.shared.personality.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.personality.UsersInfoHelper.onUserRatingsReceived (Runtime class dictionary)
- gui.shared.personality.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.personality.UsersInfoHelper.getGuiUserDataWithStatus (Runtime class dictionary)
- gui.shared.personality.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.personality.UsersInfoHelper.syncUsersInfo (Runtime class dictionary)
- gui.shared.personality.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.personality.UsersInfoHelper.getUserName (Runtime class dictionary)
- gui.shared.personality.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.personality.UsersInfoHelper.onUserNamesReceived (Runtime class dictionary)
- gui.shared.personality.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.personality.UsersInfoHelper.getUserRegionCode (Runtime class dictionary)
- gui.shared.personality.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.personality.UsersInfoHelper.getUserClanAbbrev (Runtime class dictionary)
- gui.shared.personality.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.personality.UsersInfoHelper.clear (Runtime class dictionary)
- gui.shared.personality.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.personality.UsersInfoHelper.getUserTags (Runtime class dictionary)
- gui.shared.personality.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.personality.UsersInfoHelper.buildGuiUserData (Runtime class dictionary)
- gui.shared.personality.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.personality.UsersInfoHelper.getGuiUserRating (Runtime class dictionary)
- gui.shared.personality.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.personality.UsersInfoHelper.getUserRating (Runtime class dictionary)
- gui.shared.personality.UsersInfoHelper - **DECLARES_METHOD** -> gui.shared.personality.UsersInfoHelper.getContact (Runtime class dictionary)
- gui.shared.personality.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality.IHangarSpace - **DECLARES_METHOD** -> gui.shared.personality.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.shared.personality.IHangarSpace - **DECLARES_METHOD** -> gui.shared.personality.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.shared.personality.IHangarSpace - **DECLARES_METHOD** -> gui.shared.personality.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.shared.personality.IHangarSpace - **DECLARES_METHOD** -> gui.shared.personality.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.shared.personality.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.personality.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.shared.personality.IHangarSpace - **DECLARES_METHOD** -> gui.shared.personality.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.shared.personality.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.personality.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.shared.personality.IHangarSpace - **DECLARES_METHOD** -> gui.shared.personality.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.shared.personality.IHangarSpace - **DECLARES_METHOD** -> gui.shared.personality.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.shared.personality.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.personality.IHangarSpace.space (Runtime property descriptor)
- gui.shared.personality.IHangarSpace - **DECLARES_METHOD** -> gui.shared.personality.IHangarSpace.init (Runtime class dictionary)
- gui.shared.personality.IHangarSpace - **DECLARES_METHOD** -> gui.shared.personality.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.shared.personality.IHangarSpace - **DECLARES_METHOD** -> gui.shared.personality.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.shared.personality.IHangarSpace - **DECLARES_METHOD** -> gui.shared.personality.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.shared.personality.IHangarSpace - **DECLARES_METHOD** -> gui.shared.personality.IHangarSpace.destroy (Runtime class dictionary)
- gui.shared.personality.IHangarSpace - **DECLARES_METHOD** -> gui.shared.personality.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.shared.personality.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.personality.IHangarSpace.isPremium (Runtime property descriptor)
- gui.shared.personality.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.personality.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.shared.personality.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.personality.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.shared.personality.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.personality.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.shared.personality.IHangarSpace - **DECLARES_METHOD** -> gui.shared.personality.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.shared.personality.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.personality.IHangarSpace.spaceID (Runtime property descriptor)
- gui.shared.personality.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.personality.IHangarSpace.spacePath (Runtime property descriptor)
- gui.shared.personality.IHangarSpace - **DECLARES_METHOD** -> gui.shared.personality.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.shared.personality.IHangarSpace - **DECLARES_METHOD** -> gui.shared.personality.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.shared.personality.IHangarSpace - **DECLARES_METHOD** -> gui.shared.personality.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.shared.personality.IHangarSpace - **DECLARES_METHOD** -> gui.shared.personality.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.shared.personality.IHangarSpace - **DECLARES_METHOD** -> gui.shared.personality.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.shared.personality.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.personality.IHangarSpace.inited (Runtime property descriptor)
- gui.shared.personality.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.personality.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.shared.personality.IHangarSpace - **DECLARES_METHOD** -> gui.shared.personality.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.shared.personality.ModsStatisticLogger - **INHERITS** -> uilogging.base.logger._BaseLogger (Runtime class __bases__)
- gui.shared.personality.ModsStatisticLogger - **DECLARES_METHOD** -> gui.shared.personality.ModsStatisticLogger.log (Runtime class dictionary)
- gui.shared.personality - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.shared.personality.IBoostersStateProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality.IBoostersStateProvider - **DECLARES_METHOD** -> gui.shared.personality.IBoostersStateProvider.getBoosterPriceData (Runtime class dictionary)
- gui.shared.personality.IBoostersStateProvider - **DECLARES_METHOD** -> gui.shared.personality.IBoostersStateProvider.getBoosters (Runtime class dictionary)
- gui.shared.personality.IBoostersStateProvider - **DECLARES_METHOD** -> gui.shared.personality.IBoostersStateProvider.getActiveResources (Runtime class dictionary)
- gui.shared.personality.IBoostersStateProvider - **DECLARES_METHOD** -> gui.shared.personality.IBoostersStateProvider.getActiveBoosterTypes (Runtime class dictionary)
- gui.shared.personality.IBoostersStateProvider - **DECLARES_METHOD** -> gui.shared.personality.IBoostersStateProvider.haveBooster (Runtime class dictionary)
- gui.shared.personality.IBoostersStateProvider - **DECLARES_METHOD** -> gui.shared.personality.IBoostersStateProvider.getClanReserves (Runtime class dictionary)
- gui.shared.personality.IBoostersStateProvider - **DECLARES_PROPERTY** -> gui.shared.personality.IBoostersStateProvider.personalGoodies (Runtime property descriptor)
- gui.shared.personality.IBoostersStateProvider - **DECLARES_METHOD** -> gui.shared.personality.IBoostersStateProvider.isBoosterHiddenInShop (Runtime class dictionary)
- gui.shared.personality.IBoostersStateProvider - **DECLARES_METHOD** -> gui.shared.personality.IBoostersStateProvider.getBooster (Runtime class dictionary)
- gui.shared.personality - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.shared.personality.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality.IBattleResultsService - **DECLARES_METHOD** -> gui.shared.personality.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.shared.personality.IBattleResultsService - **DECLARES_METHOD** -> gui.shared.personality.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.shared.personality.IBattleResultsService - **DECLARES_METHOD** -> gui.shared.personality.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.shared.personality.IBattleResultsService - **DECLARES_METHOD** -> gui.shared.personality.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.shared.personality.IBattleResultsService - **DECLARES_METHOD** -> gui.shared.personality.IBattleResultsService.fini (Runtime class dictionary)
- gui.shared.personality.IBattleResultsService - **DECLARES_METHOD** -> gui.shared.personality.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.shared.personality.IBattleResultsService - **DECLARES_METHOD** -> gui.shared.personality.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.shared.personality.IBattleResultsService - **DECLARES_METHOD** -> gui.shared.personality.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.shared.personality.IBattleResultsService - **DECLARES_METHOD** -> gui.shared.personality.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.shared.personality.IBattleResultsService - **DECLARES_METHOD** -> gui.shared.personality.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.shared.personality.IBattleResultsService - **DECLARES_METHOD** -> gui.shared.personality.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.shared.personality.IBattleResultsService - **DECLARES_METHOD** -> gui.shared.personality.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.shared.personality.IBattleResultsService - **DECLARES_METHOD** -> gui.shared.personality.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.shared.personality.IBattleResultsService - **DECLARES_METHOD** -> gui.shared.personality.IBattleResultsService.clear (Runtime class dictionary)
- gui.shared.personality.IBattleResultsService - **DECLARES_METHOD** -> gui.shared.personality.IBattleResultsService.postResult (Runtime class dictionary)
- gui.shared.personality.IBattleResultsService - **DECLARES_METHOD** -> gui.shared.personality.IBattleResultsService.init (Runtime class dictionary)
- gui.shared.personality.IBattleResultsService - **DECLARES_METHOD** -> gui.shared.personality.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.shared.personality.IBattleResultsService - **DECLARES_METHOD** -> gui.shared.personality.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.shared.personality.IBattleResultsService - **DECLARES_METHOD** -> gui.shared.personality.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.shared.personality.IBattleResultsService - **DECLARES_METHOD** -> gui.shared.personality.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.shared.personality.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.personality.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.personality.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.personality.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.personality.IItemsCache.items (Runtime property descriptor)
- gui.shared.personality.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.personality.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.personality.IItemsCache - **DECLARES_METHOD** -> gui.shared.personality.IItemsCache.update (Runtime class dictionary)
- gui.shared.personality.IItemsCache - **DECLARES_METHOD** -> gui.shared.personality.IItemsCache.fini (Runtime class dictionary)
- gui.shared.personality.IItemsCache - **DECLARES_METHOD** -> gui.shared.personality.IItemsCache.init (Runtime class dictionary)
- gui.shared.personality.IItemsCache - **DECLARES_METHOD** -> gui.shared.personality.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.personality.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.header_level (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.browser_customtitle (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.nations (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.tank_params (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.datetime_months_full (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.contextmenu (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.tankmen (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.internetProviderTariff (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.denunciation (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.datetime_months (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.classesShort (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.loading_battletypes (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.internetProviderName (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.levels_roman (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.levels (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.datetime_months_short (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.header_vehicletype (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.shared.personality.MENU - **DECLARES_METHOD** -> gui.shared.personality.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.shared.personality - **IMPORTS** -> helpers.uniprof (Runtime module namespace reference)
- gui.shared.personality.IRaresCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality.IRaresCache - **DECLARES_METHOD** -> gui.shared.personality.IRaresCache.getDescription (Runtime class dictionary)
- gui.shared.personality.IRaresCache - **DECLARES_METHOD** -> gui.shared.personality.IRaresCache.request (Runtime class dictionary)
- gui.shared.personality.IRaresCache - **DECLARES_METHOD** -> gui.shared.personality.IRaresCache.getAchievementImageUrl (Runtime class dictionary)
- gui.shared.personality.IRaresCache - **DECLARES_METHOD** -> gui.shared.personality.IRaresCache.getImageData (Runtime class dictionary)
- gui.shared.personality.IRaresCache - **DECLARES_METHOD** -> gui.shared.personality.IRaresCache.isLocallyLoaded (Runtime class dictionary)
- gui.shared.personality.IRaresCache - **DECLARES_METHOD** -> gui.shared.personality.IRaresCache.getTitle (Runtime class dictionary)
- gui.shared.personality.IRaresCache - **DECLARES_METHOD** -> gui.shared.personality.IRaresCache.getConditions (Runtime class dictionary)
- gui.shared.personality.IRaresCache - **DECLARES_METHOD** -> gui.shared.personality.IRaresCache.getHeroInfo (Runtime class dictionary)
- gui.shared.personality.InventoryVehiclesValidator - **INHERITS** -> account_helpers.account_validator.AccountValidator (Runtime class __bases__)
- gui.shared.personality.InventoryVehiclesValidator - **DECLARES_METHOD** -> gui.shared.personality.InventoryVehiclesValidator._InventoryVehiclesValidator__validateInventoryVehicles (Runtime class dictionary)
- gui.shared.personality.InventoryVehiclesValidator - **DECLARES_METHOD** -> gui.shared.personality.InventoryVehiclesValidator._getHandlers (Runtime class dictionary)
- gui.shared.personality - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.personality.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality.IConnectionManager - **DECLARES_METHOD** -> gui.shared.personality.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.shared.personality.IConnectionManager - **DECLARES_METHOD** -> gui.shared.personality.IConnectionManager.isConnected (Runtime class dictionary)
- gui.shared.personality.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.personality.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.shared.personality.IConnectionManager - **DECLARES_METHOD** -> gui.shared.personality.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.shared.personality.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.personality.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.shared.personality.IConnectionManager - **DECLARES_METHOD** -> gui.shared.personality.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.shared.personality.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.personality.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.shared.personality.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.personality.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.shared.personality.IConnectionManager - **DECLARES_METHOD** -> gui.shared.personality.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.shared.personality.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.personality.IConnectionManager.areaID (Runtime property descriptor)
- gui.shared.personality.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.personality.IConnectionManager.loginName (Runtime property descriptor)
- gui.shared.personality.IConnectionManager - **DECLARES_METHOD** -> gui.shared.personality.IConnectionManager.disconnect (Runtime class dictionary)
- gui.shared.personality.IConnectionManager - **DECLARES_METHOD** -> gui.shared.personality.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.shared.personality.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.personality.IConnectionManager.url (Runtime property descriptor)
- gui.shared.personality.IConnectionManager - **DECLARES_METHOD** -> gui.shared.personality.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.shared.personality.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.personality.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.shared.personality.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.personality.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.shared.personality.IConnectionManager - **DECLARES_METHOD** -> gui.shared.personality.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.shared.personality.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.personality.IConnectionManager.databaseID (Runtime property descriptor)
- gui.shared.personality.IConnectionManager - **DECLARES_METHOD** -> gui.shared.personality.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.shared.personality.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.personality.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.shared.personality.IConnectionManager - **DECLARES_METHOD** -> gui.shared.personality.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.shared.personality - **IMPORTS** -> time (Runtime module namespace reference)
- gui.shared.personality - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.shared.personality.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality.IAppLoader - **DECLARES_METHOD** -> gui.shared.personality.IAppLoader.changeSpace (Runtime class dictionary)
- gui.shared.personality.IAppLoader - **DECLARES_METHOD** -> gui.shared.personality.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.shared.personality.IAppLoader - **DECLARES_METHOD** -> gui.shared.personality.IAppLoader.createBattle (Runtime class dictionary)
- gui.shared.personality.IAppLoader - **DECLARES_METHOD** -> gui.shared.personality.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.shared.personality.IAppLoader - **DECLARES_METHOD** -> gui.shared.personality.IAppLoader.attachCursor (Runtime class dictionary)
- gui.shared.personality.IAppLoader - **DECLARES_METHOD** -> gui.shared.personality.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.shared.personality.IAppLoader - **DECLARES_METHOD** -> gui.shared.personality.IAppLoader.fini (Runtime class dictionary)
- gui.shared.personality.IAppLoader - **DECLARES_METHOD** -> gui.shared.personality.IAppLoader.createLobby (Runtime class dictionary)
- gui.shared.personality.IAppLoader - **DECLARES_METHOD** -> gui.shared.personality.IAppLoader.detachCursor (Runtime class dictionary)
- gui.shared.personality.IAppLoader - **DECLARES_METHOD** -> gui.shared.personality.IAppLoader.showLobby (Runtime class dictionary)
- gui.shared.personality.IAppLoader - **DECLARES_METHOD** -> gui.shared.personality.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.shared.personality.IAppLoader - **DECLARES_METHOD** -> gui.shared.personality.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.shared.personality.IAppLoader - **DECLARES_METHOD** -> gui.shared.personality.IAppLoader.syncCursor (Runtime class dictionary)
- gui.shared.personality.IAppLoader - **DECLARES_METHOD** -> gui.shared.personality.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.shared.personality.IAppLoader - **DECLARES_METHOD** -> gui.shared.personality.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.shared.personality.IAppLoader - **DECLARES_METHOD** -> gui.shared.personality.IAppLoader.init (Runtime class dictionary)
- gui.shared.personality.IAppLoader - **DECLARES_METHOD** -> gui.shared.personality.IAppLoader.getApp (Runtime class dictionary)
- gui.shared.personality.IAppLoader - **DECLARES_METHOD** -> gui.shared.personality.IAppLoader.handleKey (Runtime class dictionary)
- gui.shared.personality.IAppLoader - **DECLARES_METHOD** -> gui.shared.personality.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.personality.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.update (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.personality.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.personality.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.personality.ILobbyContext - **DECLARES_METHOD** -> gui.shared.personality.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)