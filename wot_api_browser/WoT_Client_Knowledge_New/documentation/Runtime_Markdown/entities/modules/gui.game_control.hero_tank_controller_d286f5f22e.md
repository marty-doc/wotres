# gui.game_control.hero_tank_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.hero_tank_controller
- **Objects:** 159
- **Updated:** 2026-12-02 11:05:20

## Objects

### gui.game_control.hero_tank_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/hero_tank_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "CACHE_SYNC_REASON", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "HeroTankController", 
    "IEventsCache", 
    "IHeroTankController", 
    "IItemsCache", 
    "ILobbyContext", 
    "IS_DEVELOPMENT", 
    "ResMgr", 
    "_ADD_HERO_STEP_NAME", 
    "_HERO_VEHICLES", 
    "_HeroTankInfo", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "first", 
    "iteritems", 
    "logging", 
    "namedtuple", 
    "random", 
    "tankmen", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.CACHE_SYNC_REASON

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.HeroTankController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_HeroTankController__addActionVehicle", 
    "_HeroTankController__applyActions", 
    "_HeroTankController__createCrew", 
    "_HeroTankController__fullUpdate", 
    "_HeroTankController__onEventsCacheSyncCompleted", 
    "_HeroTankController__onServerSettingsChanged", 
    "_HeroTankController__updateInventoryVehiclesData", 
    "_HeroTankController__updateSettings", 
    "_eventsCache", 
    "fini", 
    "getCurrentFromBoxes", 
    "getCurrentRelatedURL", 
    "getCurrentShopUrl", 
    "getCurrentTankCD", 
    "getCurrentTankCrew", 
    "getCurrentTankStyleId", 
    "getCurrentVehicleName", 
    "getRandomTankCD", 
    "init", 
    "isEnabled", 
    "itemsCache", 
    "lobbyContext", 
    "onAvatarBecomePlayer", 
    "onLobbyStarted", 
    "setDebugTankCD", 
    "setEnabled", 
    "setInteractive"
  ], 
  "bases": [
    "skeletons.gui.game_control.IHeroTankController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__addActionVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__applyActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__createCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crewXml, vCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__fullUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__onEventsCacheSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__updateInventoryVehiclesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### gui.game_control.hero_tank_controller.HeroTankController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.HeroTankController.getCurrentFromBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.HeroTankController.getCurrentRelatedURL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.HeroTankController.getCurrentShopUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### gui.game_control.hero_tank_controller.HeroTankController.getCurrentTankCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.HeroTankController.getCurrentTankCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.HeroTankController.getCurrentTankStyleId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.HeroTankController.getCurrentVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.game_control.hero_tank_controller.HeroTankController.getRandomTankCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.HeroTankController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.HeroTankController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.HeroTankController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.HeroTankController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.HeroTankController.setDebugTankCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, debugTankCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Vehicles

### gui.game_control.hero_tank_controller.HeroTankController.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.HeroTankController.setInteractive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interactive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.hero_tank_controller.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.hero_tank_controller.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.hero_tank_controller.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.hero_tank_controller.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.hero_tank_controller.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.hero_tank_controller.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.hero_tank_controller.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.hero_tank_controller.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.hero_tank_controller.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.hero_tank_controller.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.hero_tank_controller.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.hero_tank_controller.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.hero_tank_controller.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.hero_tank_controller.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.hero_tank_controller.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.hero_tank_controller.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.hero_tank_controller.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.hero_tank_controller.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.hero_tank_controller.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.hero_tank_controller.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.hero_tank_controller.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.hero_tank_controller.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.hero_tank_controller.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.hero_tank_controller.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.hero_tank_controller.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.hero_tank_controller.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.hero_tank_controller.IHeroTankController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "getCurrentFromBoxes", 
    "getCurrentRelatedURL", 
    "getCurrentShopUrl", 
    "getCurrentTankCD", 
    "getCurrentTankCrew", 
    "getCurrentTankStyleId", 
    "getCurrentVehicleName", 
    "getRandomTankCD", 
    "isEnabled", 
    "onInteractive", 
    "onUpdated", 
    "setDebugTankCD", 
    "setEnabled", 
    "setInteractive"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IHeroTankController.getCurrentFromBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IHeroTankController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IHeroTankController.getCurrentRelatedURL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IHeroTankController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IHeroTankController.getCurrentShopUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IHeroTankController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### gui.game_control.hero_tank_controller.IHeroTankController.getCurrentTankCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IHeroTankController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IHeroTankController.getCurrentTankCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IHeroTankController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IHeroTankController.getCurrentTankStyleId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IHeroTankController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IHeroTankController.getCurrentVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IHeroTankController"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.game_control.hero_tank_controller.IHeroTankController.getRandomTankCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IHeroTankController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IHeroTankController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IHeroTankController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IHeroTankController.setDebugTankCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, debugTankCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IHeroTankController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Vehicles

### gui.game_control.hero_tank_controller.IHeroTankController.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IHeroTankController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IHeroTankController.setInteractive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interactive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IHeroTankController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller.IItemsCache"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.game_control.hero_tank_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.hero_tank_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.hero_tank_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.hero_tank_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.hero_tank_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.hero_tank_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.hero_tank_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.hero_tank_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.hero_tank_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.hero_tank_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.hero_tank_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.hero_tank_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.hero_tank_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.hero_tank_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.hero_tank_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.hero_tank_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.hero_tank_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.hero_tank_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.hero_tank_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.hero_tank_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.hero_tank_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.hero_tank_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.hero_tank_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.hero_tank_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.hero_tank_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.hero_tank_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.hero_tank_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.hero_tank_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.hero_tank_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.hero_tank_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.hero_tank_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.hero_tank_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.hero_tank_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.hero_tank_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.hero_tank_controller.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller._ADD_HERO_STEP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

add_HeroVehicle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller._HERO_VEHICLES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hero_vehicles

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.game_control.hero_tank_controller._HeroTankInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_HeroTankInfo(url, styleID, crew, name, shopUrl, fromBoxes)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "crew", 
    "fromBoxes", 
    "name", 
    "shopUrl", 
    "styleID", 
    "url"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.hero_tank_controller._HeroTankInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller._HeroTankInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller._HeroTankInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _HeroTankInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller._HeroTankInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller._HeroTankInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _HeroTankInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.hero_tank_controller._HeroTankInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller._HeroTankInfo.crew

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller._HeroTankInfo"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller._HeroTankInfo.fromBoxes

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller._HeroTankInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller._HeroTankInfo.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller._HeroTankInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller._HeroTankInfo.shopUrl

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller._HeroTankInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### gui.game_control.hero_tank_controller._HeroTankInfo.styleID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller._HeroTankInfo"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller._HeroTankInfo.url

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller._HeroTankInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Vehicles

### gui.game_control.hero_tank_controller.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.hero_tank_controller.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.game_control.hero_tank_controller.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

## Relationships

- gui.game_control.hero_tank_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.hero_tank_controller - **IMPORTS** -> random (Runtime module namespace reference)
- gui.game_control.hero_tank_controller.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.hero_tank_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.hero_tank_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.hero_tank_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.hero_tank_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.hero_tank_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.hero_tank_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.hero_tank_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.hero_tank_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IHeroTankController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.hero_tank_controller.IHeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IHeroTankController.getCurrentFromBoxes (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IHeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IHeroTankController.getCurrentRelatedURL (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IHeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IHeroTankController.getCurrentTankStyleId (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IHeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IHeroTankController.getRandomTankCD (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IHeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IHeroTankController.isEnabled (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IHeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IHeroTankController.getCurrentShopUrl (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IHeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IHeroTankController.setDebugTankCD (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IHeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IHeroTankController.setEnabled (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IHeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IHeroTankController.getCurrentVehicleName (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IHeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IHeroTankController.getCurrentTankCrew (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IHeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IHeroTankController.setInteractive (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IHeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IHeroTankController.getCurrentTankCD (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController - **INHERITS** -> skeletons.gui.game_control.IHeroTankController (Runtime class __bases__)
- gui.game_control.hero_tank_controller.HeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.HeroTankController.setEnabled (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__onEventsCacheSyncCompleted (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__applyActions (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.HeroTankController.getCurrentShopUrl (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.HeroTankController.getCurrentTankCrew (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.HeroTankController.fini (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.HeroTankController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.HeroTankController.getCurrentVehicleName (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.HeroTankController.setInteractive (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__addActionVehicle (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__fullUpdate (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.HeroTankController.setDebugTankCD (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.HeroTankController.getCurrentRelatedURL (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.HeroTankController.getCurrentTankStyleId (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.HeroTankController.getRandomTankCD (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.HeroTankController.isEnabled (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.HeroTankController.getCurrentFromBoxes (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__updateInventoryVehiclesData (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.HeroTankController.init (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.HeroTankController.getCurrentTankCD (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.HeroTankController.onLobbyStarted (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__createCrew (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__updateSettings (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.hero_tank_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.hero_tank_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.hero_tank_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.hero_tank_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.hero_tank_controller.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.hero_tank_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getGroups (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.hero_tank_controller.IEventsCache.prefetcher (Runtime property descriptor)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.fini (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.hero_tank_controller.IEventsCache.questsProgress (Runtime property descriptor)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getCompensation (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.hero_tank_controller.IEventsCache.isStarted (Runtime property descriptor)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.start (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getQuests (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.hero_tank_controller.IEventsCache.waitForSync (Runtime property descriptor)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.stop (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.init (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.clear (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getRentAction (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getEvents (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getActions (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.update (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getItemAction (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.game_control.hero_tank_controller.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.hero_tank_controller - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.game_control.hero_tank_controller - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.game_control.hero_tank_controller - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- gui.game_control.hero_tank_controller._HeroTankInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.hero_tank_controller._HeroTankInfo - **DECLARES_PROPERTY** -> gui.game_control.hero_tank_controller._HeroTankInfo.shopUrl (Runtime property descriptor)
- gui.game_control.hero_tank_controller._HeroTankInfo - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller._HeroTankInfo._make (Runtime class dictionary)
- gui.game_control.hero_tank_controller._HeroTankInfo - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller._HeroTankInfo._replace (Runtime class dictionary)
- gui.game_control.hero_tank_controller._HeroTankInfo - **DECLARES_METHOD** -> gui.game_control.hero_tank_controller._HeroTankInfo._asdict (Runtime class dictionary)
- gui.game_control.hero_tank_controller._HeroTankInfo - **DECLARES_PROPERTY** -> gui.game_control.hero_tank_controller._HeroTankInfo.fromBoxes (Runtime property descriptor)
- gui.game_control.hero_tank_controller._HeroTankInfo - **DECLARES_PROPERTY** -> gui.game_control.hero_tank_controller._HeroTankInfo.name (Runtime property descriptor)
- gui.game_control.hero_tank_controller._HeroTankInfo - **DECLARES_PROPERTY** -> gui.game_control.hero_tank_controller._HeroTankInfo.url (Runtime property descriptor)
- gui.game_control.hero_tank_controller._HeroTankInfo - **DECLARES_PROPERTY** -> gui.game_control.hero_tank_controller._HeroTankInfo.crew (Runtime property descriptor)
- gui.game_control.hero_tank_controller._HeroTankInfo - **DECLARES_PROPERTY** -> gui.game_control.hero_tank_controller._HeroTankInfo.styleID (Runtime property descriptor)
- gui.game_control.hero_tank_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.hero_tank_controller - **IMPORTS** -> Event (Runtime module namespace reference)