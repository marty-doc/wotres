# gui.pet_system.pet_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.pet_system.pet_controller
- **Objects:** 279
- **Updated:** 2026-12-02 11:14:50

## Objects

### gui.pet_system.pet_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/pet_system/pet_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "BigWorld", 
    "CameraRelatedEvents", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "EventManager", 
    "FirstClickSynergyProcessor", 
    "IFadingController", 
    "IGlobalListener", 
    "IHangarGuiController", 
    "IHangarLoadingController", 
    "IHangarSpace", 
    "IItemsCache", 
    "ILobbyContext", 
    "INVALID_EVENT_ID", 
    "INVALID_PET_ID", 
    "IPetSystemController", 
    "PETS_SYSTEM_PDATA_KEY", 
    "PS_PDATA_KEYS", 
    "PetAchievementAnimation", 
    "PetEventFullscreenWindowState", 
    "PetEventOpenProcessor", 
    "PetHangarObject", 
    "PetPrefabProxy", 
    "PetPromoConsts", 
    "PetPurchaseProcessor", 
    "PetSounds", 
    "PetStateBehavior", 
    "PetStorageObserver", 
    "PetSystemController", 
    "PetSystemGeneralConsts", 
    "SYS_MESSAGE_TYPE", 
    "SoundGroups", 
    "StoragePrefabProxy", 
    "SynergyItem", 
    "WindowLayer", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "g_messengerEvents", 
    "g_playerEvents", 
    "getLobbyStateMachine", 
    "openPetEventFullscreenWindow", 
    "pet_constants", 
    "random", 
    "showPetEventView", 
    "wg_async"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.ARENA_BONUS_TYPE_CAPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 195, 
  "attribute_names": [
    "ACHIEVEMENT_CONDITIONS_EXT", 
    "ADDITIONAL_XP_POSTBATTLE", 
    "AFL_ENABLED", 
    "AI_ONLY_VICTORY", 
    "ALLY_STUN_PENALTY", 
    "ALLY_STUN_TEAM_KILL", 
    "ALLY_TEAM_KILL", 
    "ALL_TRACERS_VISIBLE", 
    "ANONYMIZER", 
    "ANONYMIZER_ENEMY_TEAM", 
    "ARENA_COMMANDS", 
    "ARENA_INFO", 
    "AUTOSHOOT_RELAXATION", 
    "AVATAR_QUESTS", 
    "BALANCE_BATTLE_MODIFIERS", 
    "BATTLEROYALE", 
    "BATTLE_NOTIFIER", 
    "BECOME_AN_OBSERVER_AFTER_DEATH", 
    "BOOSTERS", 
    "CLAN_BOOSTERS", 
    "COMMENDATIONS_LIVE_TAGS", 
    "COMMENDATIONS_MESSAGES", 
    "COMMON_CHAT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CONE_VISIBILITY", 
    "CREDITS", 
    "CREW_IMMUNE_TO_DAMAGE", 
    "CREW_XP", 
    "CUSTOMIZATION_PROGRESSION", 
    "CUSTOM_ALLY_DAMAGE_EFFECT", 
    "CYBERSPORT_RATING", 
    "DAILY_MULTIPLIED_XP", 
    "DAILY_QUESTS", 
    "DAMAGE_VEHICLE", 
    "DEATHZONES", 
    "DEATH_ZONES", 
    "DESTRUCTIBLE_ENTITIES", 
    "DETAILED_XP", 
    "DISABLE_ARENA_REUSE", 
    "DISABLE_ARTY_AIMING_MODE", 
    "DISABLE_AUTO_AIM", 
    "DISABLE_DEFAULT_SIXTH_SENSE", 
    "DISABLE_SNIPER_AIMING_MODE", 
    "DISABLE_TURRET_DETACH", 
    "DISABLE_VISUAL_SCRIPT", 
    "DOG_TAG", 
    "DONT_SHOW_BATTLE_RESULTS_IMMEDIATELY", 
    "DOSSIER_15X15", 
    "DOSSIER_30X30", 
    "DOSSIER_7X7", 
    "DOSSIER_ACHIEVEMENTS", 
    "DOSSIER_ACHIEVEMENTS_15X15", 
    "DOSSIER_ACHIEVEMENTS_7X7", 
    "DOSSIER_ACHIEVEMENTS_EPIC_BATTLE", 
    "DOSSIER_ACHIEVEMENTS_FALLOUT", 
    "DOSSIER_ACHIEVEMENTS_RANKED15X15", 
    "DOSSIER_ACHIEVEMENTS_RATED7X7", 
    "DOSSIER_ACHIEVEMENTS_SORTIE", 
    "DOSSIER_CLAN", 
    "DOSSIER_EPIC_BATTLE", 
    "DOSSIER_FALLOUT", 
    "DOSSIER_FORT_BATTLE", 
    "DOSSIER_GLOBAL_MAP", 
    "DOSSIER_KILL_LIST", 
    "DOSSIER_MARKS_ON_GUN", 
    "DOSSIER_MARK_OF_MASTERY", 
    "DOSSIER_MAX15X15", 
    "DOSSIER_MAX30X30", 
    "DOSSIER_MAX7X7", 
    "DOSSIER_MAXFALLOUT", 
    "DOSSIER_MAXFORTBATTLE", 
    "DOSSIER_MAXRANKED", 
    "DOSSIER_MAXRATED7X7", 
    "DOSSIER_MAXSORTIE", 
    "DOSSIER_MAX_EPIC_BATTLE", 
    "DOSSIER_RANKED", 
    "DOSSIER_RATED7X7", 
    "DOSSIER_SORTIE", 
    "DOSSIER_TOTAL", 
    "DYN_SQUADS", 
    "EPIC", 
    "EVENT_BOOSTERS", 
    "EXTENDED_SPG_MECHANICS", 
    "EXTERNAL_WINNER_PROCESSOR", 
    "FAIRPLAY", 
    "FLAG_MECHANICS", 
    "FOLLOW_WINNER", 
    "FORCE_AI", 
    "FORCE_DROWN", 
    "FORT_BATTLE", 
    "FREE_AMMO", 
    "FREE_BATTLE_RESOURCES", 
    "FREE_XP", 
    "GRINCH", 
    "HEALTH_BROADCAST", 
    "HIGHLIGHT_BOTS_AS_PLAYERS_IN_BC", 
    "HOLIDAY_OPS_BONUSES", 
    "INFINITE_AMMO", 
    "INTERACTIVE_STATS", 
    "IN_BATTLE_UPGRADES", 
    "IN_BATTLE_XP", 
    "LASER_SIGHT", 
    "LAST_STAND", 
    "LIFT_OVER", 
    "LOG_ALL_VEHICLES", 
    "LOOT", 
    "LOOT_DROP", 
    "MAPBOX", 
    "MATCHMAKER_STATS", 
    "META", 
    "MULTITEAMS", 
    "NOVICE_STATS", 
    "NO_ALLY_DAMAGE", 
    "NO_ART_PREPARATION", 
    "NO_EMPTY_VITAL_HISTORY", 
    "NO_PREBATTLE_MARKERS", 
    "NO_PREFAB_EFFECTS", 
    "NO_RECONNECT", 
    "NO_REMOVE_RENTED_STYLE", 
    "OBSERVER_INFO", 
    "OBSERVER_SEES_ALL", 
    "OVERRIDE_BONUS_CAPS", 
    "OVERTIME_MECHANIC", 
    "PET_SYSTEM_BONUSES", 
    "PIGGY_BANK_CREDITS", 
    "PIGGY_BANK_FREE_XP", 
    "PLAYER_RANK_MECHANICS", 
    "PLAYER_SATISFACTION_RATING", 
    "POINTS_OF_INTEREST", 
    "PREM_CREDITS", 
    "PREM_DYN_CURRENCIES", 
    "PREM_QUESTS", 
    "PREM_SQUAD_CREDITS", 
    "PREM_TMEN_XP", 
    "PREM_VEHICLE", 
    "PREM_XP", 
    "PRESTIGE_SYSTEM", 
    "PRESTIGE_SYSTEM_HUD", 
    "PRE_BATTLE_HIGHLIGHTS", 
    "PROTECTION_ZONE", 
    "QUESTS", 
    "RADAR", 
    "RAGE_MECHANICS", 
    "RANKED", 
    "RANSOM_IN", 
    "RANSOM_OUT", 
    "RECOVERY_MECHANIC", 
    "REFSYSTEM_20_BONUS", 
    "REF_SYSTEM_BONUS", 
    "RENT_BATTLES_COUNTED", 
    "REPAIR_MECHANICS", 
    "RESOURCE_POINTS", 
    "RESPAWN", 
    "RESULTS", 
    "REWARD_FOR_ACHIEVEMENT", 
    "RIGGED_BATTLE_PENALTY", 
    "ROLE_SYSTEM", 
    "RTS_COMPONENT", 
    "SAFE_TO_LEAVE", 
    "SECTOR_MECHANICS", 
    "SERVER_REPLAY", 
    "SPAM_PROTECTION", 
    "SPAWN_KEY_POINTS", 
    "SQUADS", 
    "SQUAD_MULTITEAMS", 
    "SQUAD_XP", 
    "STAT_TRACKERS_STATS", 
    "STEP_REPAIR_MECHANIC", 
    "SUPPORT_AI", 
    "SWITCH_SETUPS", 
    "TEAM_HEALTH_BAR", 
    "TKILL_RATING", 
    "TRIGGERS", 
    "VEHICLES_AREA_MARKER", 
    "VEHICLES_SPAWN_LIST_STORAGE", 
    "VEHICLE_IN_BATTLE_SELECTION", 
    "VEHICLE_NO_DAMAGE_FROM_STATICS", 
    "VEHICLE_REMOVAL", 
    "VICTORY_DEFEAT_MESSAGE", 
    "VISION_OVERRIDE", 
    "VPP_MODIFICATIONS", 
    "W2GT", 
    "WIN_POINTS_MECHANICS", 
    "WOT_PLUS_PRO_BOOST", 
    "XP", 
    "_ARENA_BONUS_TYPE_CAPS__RULES", 
    "_typeToCaps", 
    "check", 
    "checkAll", 
    "checkAny", 
    "get", 
    "init"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.ARENA_BONUS_TYPE_CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.ARENA_BONUS_TYPE_CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.ARENA_BONUS_TYPE_CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.ARENA_BONUS_TYPE_CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.ARENA_BONUS_TYPE_CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.CameraRelatedEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CAMERA_ENTITY_UPDATED", 
    "FORCE_DISABLE_CAMERA_MOVEMENT", 
    "FORCE_DISABLE_IDLE_PARALAX_MOVEMENT", 
    "IDLE_CAMERA", 
    "LOBBY_VIEW_MOUSE_MOVE", 
    "ON_RESIZE", 
    "VEHICLE_LOADING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.pet_system.pet_controller.EVENT_BUS_SCOPE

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_controller.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.Event"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_controller.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_controller.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.EventManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_controller.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.EventManager"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.EventManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_controller.FirstClickSynergyProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.pet_system.processor.PetSystemProcessor"
  ]
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables

### gui.pet_system.pet_controller.FirstClickSynergyProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.FirstClickSynergyProcessor"
}

**Additional Topics:** Platform and System Integration, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.pet_system.pet_controller.IFadingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "hide", 
    "show"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IFadingController.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IFadingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IFadingController.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IFadingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IGlobalListener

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_controller.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IGlobalListener"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Events and Handlers

### gui.pet_system.pet_controller.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IGlobalListener"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Events and Handlers

### gui.pet_system.pet_controller.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IGlobalListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_controller.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IGlobalListener"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_controller.IHangarGuiController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarGuiController.IHangarGuiDynamicEconomics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarGuiController.IHangarGuiProvidersHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarGuiController.IHangarGuiScaleformController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarGuiController.IHangarGuiSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarGuiController.currentGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarGuiController.dynamicEconomics

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarGuiController.sfController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarLoadingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isHangarLoadedAfterLogin", 
    "onHangarLoadedAfterLogin"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarLoadingController.isHangarLoadedAfterLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IHangarLoadingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarSpace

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.pet_system.pet_controller.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Entities and Components

### gui.pet_system.pet_controller.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Entities and Components

### gui.pet_system.pet_controller.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.pet_system.pet_controller.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.pet_system.pet_controller.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Hangar and Garage

### gui.pet_system.pet_controller.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.pet_system.pet_controller.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.pet_system.pet_controller.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.pet_system.pet_controller.IItemsCache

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Vehicles

### gui.pet_system.pet_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.ILobbyContext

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.pet_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.pet_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.pet_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.pet_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.pet_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.pet_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.pet_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.pet_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.pet_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.pet_system.pet_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.pet_system.pet_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Localization and Text

### gui.pet_system.pet_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.pet_system.pet_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.pet_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.pet_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.pet_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.pet_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.pet_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Localization and Text

### gui.pet_system.pet_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.pet_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.pet_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.pet_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.pet_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.pet_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.pet_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Localization and Text

### gui.pet_system.pet_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.pet_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.pet_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.pet_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.pet_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Localization and Text

### gui.pet_system.pet_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.pet_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.pet_system.pet_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.pet_system.pet_controller.INVALID_EVENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_controller.INVALID_PET_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "addPetDev", 
    "addSynergyDev", 
    "buyPet", 
    "canInteractInHangar", 
    "changePet", 
    "checkBonusCapsForPetBonus", 
    "commandSender", 
    "getActiveEvent", 
    "getActivePet", 
    "getAvailableBonuses", 
    "getAvailableNames", 
    "getBonusConfig", 
    "getGeneralConfig", 
    "getPetEventConfig", 
    "getPetIDInHangar", 
    "getPetSynergyConfig", 
    "getPetsConfig", 
    "getPetsPromoConfig", 
    "getStateBehavior", 
    "getUnlockedAndPromoPets", 
    "getUnlockedPets", 
    "haveActivePromotion", 
    "isEnabled", 
    "isFirstClickEnable", 
    "isInEventFullscreen", 
    "isInStorage", 
    "isPetInHangarPromoting", 
    "onStorageEntered", 
    "onStorageExited", 
    "onUpdateActivePet", 
    "onUpdateAppliedBonus", 
    "onUpdateCanInteractInHangar", 
    "onUpdateEventData", 
    "onUpdatePrefab", 
    "onUpdateSynergy", 
    "onUpdateUnlockedPetsIDs", 
    "petInHangar", 
    "petProxy", 
    "requester", 
    "selectActivePet", 
    "selectPetName", 
    "selectPetStateBehavior", 
    "sendFirstClick", 
    "showEventView", 
    "storageProxy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.addPetDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.addSynergyDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.buyPet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.canInteractInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.changePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.checkBonusCapsForPetBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.commandSender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.getActiveEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.getActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.getAvailableBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.getAvailableNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.getBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_controller.IPetSystemController.getGeneralConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_controller.IPetSystemController.getPetEventConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.getPetIDInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.getPetSynergyConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_controller.IPetSystemController.getPetsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_controller.IPetSystemController.getPetsPromoConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_controller.IPetSystemController.getStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.getUnlockedAndPromoPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.getUnlockedPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.haveActivePromotion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.isFirstClickEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.isInEventFullscreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.isInStorage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.isPetInHangarPromoting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.onStorageEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.onStorageExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.petInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.petProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.pet_system.pet_controller.IPetSystemController.selectActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.selectPetName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID, nameID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.selectPetStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateBehavior)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.sendFirstClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.showEventView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_controller.IPetSystemController.storageProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PETS_SYSTEM_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pets_system

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PS_PDATA_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ACTIVE_BONUS", 
    "ACTIVE_EVENT", 
    "ACTIVE_PETID", 
    "ACTIVE_STATE_BEHAVIOR", 
    "APPLIED_BONUSES", 
    "BONUS", 
    "EVENTS_DATA", 
    "SELECTED_NAME", 
    "STORAGE", 
    "SYNERGY_FIRST_CLICK", 
    "SYNERGY_LEVEL", 
    "SYNERGY_POINTS", 
    "SYNERGY_STORAGE", 
    "UNLOCKED_PETS_IDS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetAchievementAnimation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "Warrior"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetEventFullscreenWindowState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_PetEventFullscreenWindowState__onSpaceChanged", 
    "_PetEventFullscreenWindowState__switchCamera", 
    "_getEvents", 
    "_onEntered", 
    "_onExited", 
    "addNavigationTransition", 
    "fadeManager", 
    "hangarSpace", 
    "petController"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Platform and System Integration

### gui.pet_system.pet_controller.PetEventFullscreenWindowState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetEventFullscreenWindowState"
}

**Additional Topics:** Platform and System Integration

### gui.pet_system.pet_controller.PetEventFullscreenWindowState._PetEventFullscreenWindowState__onSpaceChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetEventFullscreenWindowState"
}

**Additional Topics:** Platform and System Integration

### gui.pet_system.pet_controller.PetEventFullscreenWindowState._PetEventFullscreenWindowState__switchCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetEventFullscreenWindowState"
}

**Additional Topics:** Platform and System Integration

### gui.pet_system.pet_controller.PetEventFullscreenWindowState._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetEventFullscreenWindowState"
}

**Additional Topics:** Platform and System Integration

### gui.pet_system.pet_controller.PetEventFullscreenWindowState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetEventFullscreenWindowState"
}

**Additional Topics:** Platform and System Integration

### gui.pet_system.pet_controller.PetEventFullscreenWindowState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetEventFullscreenWindowState"
}

**Additional Topics:** Platform and System Integration

### gui.pet_system.pet_controller.PetEventFullscreenWindowState.addNavigationTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetEventFullscreenWindowState"
}

**Additional Topics:** Platform and System Integration

### gui.pet_system.pet_controller.PetEventOpenProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.pet_system.processor.PetSystemProcessor"
  ]
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.pet_system.pet_controller.PetEventOpenProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetEventOpenProcessor"
}

**Additional Topics:** Platform and System Integration, Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.pet_system.pet_controller.PetHangarObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "PET", 
    "STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.PetPrefabProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_PetPrefabProxy__onMoveToStorage", 
    "cameraIdle", 
    "clear", 
    "closeEventScreen", 
    "exitStorage", 
    "firstClick", 
    "getPlaceName", 
    "gotMedal", 
    "hangarSpace", 
    "login", 
    "moveToStorage", 
    "onServerSettingsChanged", 
    "openEventScreen", 
    "petPrefabState", 
    "petStaticTrigger", 
    "petSynergyLevel", 
    "placeName", 
    "setPetStaticTrigger", 
    "setPlaceName", 
    "setPrefabStateName", 
    "setSynergyLevel", 
    "stopMoveToStorage", 
    "triggerAnimation", 
    "updateClientDiff"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetPrefabProxy._PetPrefabProxy__onMoveToStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetPrefabProxy"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetPrefabProxy.cameraIdle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAFK)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetPrefabProxy"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetPrefabProxy.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetPrefabProxy"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetPrefabProxy.closeEventScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetPrefabProxy"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_controller.PetPrefabProxy.exitStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetPrefabProxy"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetPrefabProxy.firstClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetPrefabProxy"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetPrefabProxy.getPlaceName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetPrefabProxy"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetPrefabProxy.gotMedal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetPrefabProxy"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetPrefabProxy.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetPrefabProxy"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetPrefabProxy.moveToStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetPrefabProxy"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetPrefabProxy.onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetPrefabProxy"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetPrefabProxy.openEventScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetPrefabProxy"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_controller.PetPrefabProxy.petPrefabState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.PetPrefabProxy"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetPrefabProxy.petStaticTrigger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.PetPrefabProxy"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetPrefabProxy.petSynergyLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.PetPrefabProxy"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetPrefabProxy.placeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.PetPrefabProxy"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetPrefabProxy.setPetStaticTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, staticTrigger)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetPrefabProxy"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetPrefabProxy.setPlaceName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, placeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetPrefabProxy"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetPrefabProxy.setPrefabStateName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetPrefabProxy"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetPrefabProxy.setSynergyLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, synergyLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetPrefabProxy"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetPrefabProxy.stopMoveToStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetPrefabProxy"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetPrefabProxy.triggerAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetPrefabProxy"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetPrefabProxy.updateClientDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetPrefabProxy"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetPromoConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CONFIG_NAME", 
    "INGAME_LINK", 
    "IS_ENABLED", 
    "PET", 
    "PETS", 
    "PET_ID", 
    "SHOP_URL", 
    "SOURCES", 
    "URL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetPurchaseProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.pet_system.processor.PetSystemProcessor"
  ]
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.pet_system.pet_controller.PetPurchaseProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetPurchaseProcessor"
}

**Additional Topics:** Platform and System Integration, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.pet_system.pet_controller.PetSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "HIGHLIGHT", 
    "PET_EVENT_HIGHLIGHT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetStateBehavior

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "BASIC", 
    "CALM", 
    "HIDDEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetStorageObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.StateIdsObserver"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.pet_system.pet_controller.PetStorageObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetStorageObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.pet_system.pet_controller.PetStorageObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetStorageObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.pet_system.pet_controller.PetStorageObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetStorageObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.pet_system.pet_controller.PetSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 70, 
  "attribute_names": [
    "_OPEN_EVENT_COOLDOWN", 
    "_PetSystemController__cameraIdle", 
    "_PetSystemController__getRandomPromoPetID", 
    "_PetSystemController__hangarGuiCtrl", 
    "_PetSystemController__hangarLoadingController", 
    "_PetSystemController__onClientUpdated", 
    "_PetSystemController__onPetObjectPresenterClosing", 
    "_PetSystemController__onPetObjectPresenterLoading", 
    "_PetSystemController__onServerSettingsChanged", 
    "_PetSystemController__openEvent", 
    "_PetSystemController__playSound", 
    "_PetSystemController__showMedalAnimation", 
    "_addListeners", 
    "_onHangarLoadedAfterLogin", 
    "_removeListeners", 
    "activateEvent", 
    "addPetDev", 
    "addSynergyDev", 
    "buyPet", 
    "canInteractInHangar", 
    "changePet", 
    "checkBonusCapsForPetBonus", 
    "commandSender", 
    "fadeManager", 
    "fini", 
    "getActiveEvent", 
    "getActivePet", 
    "getAvailableBonuses", 
    "getAvailableNames", 
    "getBonusConfig", 
    "getCurrentName", 
    "getGeneralConfig", 
    "getPetEventConfig", 
    "getPetIDInHangar", 
    "getPetSynergyConfig", 
    "getPetsConfig", 
    "getPetsPromoConfig", 
    "getStateBehavior", 
    "getSystemConfig", 
    "getUnlockedAndPromoPets", 
    "getUnlockedPets", 
    "handleChat", 
    "hangarSpace", 
    "haveActivePromotion", 
    "init", 
    "isEnabled", 
    "isFirstClickEnable", 
    "isInEventFullscreen", 
    "isInStorage", 
    "isPetInHangarPromoting", 
    "itemsCache", 
    "lobbyContext", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onStorageEntered", 
    "onStorageExited", 
    "petInHangar", 
    "petProxy", 
    "requester", 
    "selectActivePet", 
    "selectPetName", 
    "selectPetStateBehavior", 
    "sendFirstClick", 
    "showEventView", 
    "storageProxy"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener", 
    "skeletons.gui.pet_system.IPetSystemController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController._PetSystemController__cameraIdle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController._PetSystemController__getRandomPromoPetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController._PetSystemController__onClientUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController._PetSystemController__onPetObjectPresenterClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController._PetSystemController__onPetObjectPresenterLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController._PetSystemController__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController._PetSystemController__openEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController._PetSystemController__playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController._PetSystemController__showMedalAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController._onHangarLoadedAfterLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.activateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.addPetDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.addSynergyDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.buyPet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.canInteractInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.changePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.checkBonusCapsForPetBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.commandSender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.getActiveEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.getActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.getAvailableBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.getAvailableNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.getBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_controller.PetSystemController.getCurrentName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.getGeneralConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_controller.PetSystemController.getPetEventConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.getPetIDInHangar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.getPetSynergyConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_controller.PetSystemController.getPetsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_controller.PetSystemController.getPetsPromoConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_controller.PetSystemController.getStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.getSystemConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.pet_system.pet_controller.PetSystemController.getUnlockedAndPromoPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.getUnlockedPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.handleChat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.pet_system.pet_controller.PetSystemController.haveActivePromotion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.isFirstClickEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.isInEventFullscreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.isInStorage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.isPetInHangarPromoting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.onStorageEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.onStorageExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.petInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.petProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.pet_system.pet_controller.PetSystemController.selectActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.selectPetName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID, nameID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.selectPetStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateBehavior)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.sendFirstClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.showEventView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemController.storageProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.PetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.PetSystemGeneralConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BONUSES_PER_DAY", 
    "CONFIG_NAME", 
    "ENABLED", 
    "EVENT_MAX_BATTLES", 
    "EVENT_MIN_BATTLES", 
    "EVENT_PER_DAY", 
    "SHOW_CASE_ENABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.StoragePrefabProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear", 
    "onServerSettingsChanged", 
    "setStorageStaticTrigger", 
    "storageStaticTrigger", 
    "updateClientDiff"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.StoragePrefabProxy.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.StoragePrefabProxy"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.StoragePrefabProxy.onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.StoragePrefabProxy"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.StoragePrefabProxy.setStorageStaticTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, staticTrigger)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.StoragePrefabProxy"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.StoragePrefabProxy.storageStaticTrigger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_controller.StoragePrefabProxy"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.StoragePrefabProxy.updateClientDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.StoragePrefabProxy"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.SynergyItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getSynergyLevel", 
    "getSynergyLevels", 
    "getSynergyPoints", 
    "getSynergyProgression", 
    "isFirstClickSynergyAvailable", 
    "isMaxSynergyLevel", 
    "petController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.SynergyItem.getSynergyLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.SynergyItem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.SynergyItem.getSynergyLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.SynergyItem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.SynergyItem.getSynergyPoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.SynergyItem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.SynergyItem.getSynergyProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.SynergyItem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.pet_system.pet_controller.SynergyItem.isFirstClickSynergyAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.SynergyItem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.SynergyItem.isMaxSynergyLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.pet_controller.SynergyItem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables

### gui.pet_system.pet_controller.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_controller.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.pet_system.pet_controller.openPetEventFullscreenWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.pet_system.pet_controller.showPetEventView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.pet_system.pet_controller.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Platform and System Integration

## Relationships

- gui.pet_system.pet_controller.PetSystemController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.pet_system.pet_controller.PetSystemController - **INHERITS** -> skeletons.gui.pet_system.IPetSystemController (Runtime class __bases__)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.PetSystemController.storageProxy (Runtime property descriptor)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.PetSystemController.petProxy (Runtime property descriptor)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.PetSystemController.canInteractInHangar (Runtime property descriptor)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.handleChat (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.fini (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.PetSystemController.commandSender (Runtime property descriptor)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController._PetSystemController__onServerSettingsChanged (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.sendFirstClick (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.PetSystemController.isEnabled (Runtime property descriptor)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.PetSystemController.isInEventFullscreen (Runtime property descriptor)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.init (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.getGeneralConfig (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.onStorageEntered (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.addPetDev (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.getPetsPromoConfig (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController._removeListeners (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController._addListeners (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.getPetIDInHangar (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.getPetsConfig (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.PetSystemController.petInHangar (Runtime property descriptor)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.addSynergyDev (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController._onHangarLoadedAfterLogin (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.getAvailableNames (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.changePet (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.onAccountBecomePlayer (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.getAvailableBonuses (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController._PetSystemController__getRandomPromoPetID (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController._PetSystemController__showMedalAnimation (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.selectPetStateBehavior (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.getStateBehavior (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.getPetEventConfig (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.getUnlockedPets (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.haveActivePromotion (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController._PetSystemController__onClientUpdated (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.activateEvent (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.isFirstClickEnable (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.onStorageExited (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.getCurrentName (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController._PetSystemController__playSound (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController._PetSystemController__onPetObjectPresenterClosing (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.showEventView (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.getSystemConfig (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController._PetSystemController__openEvent (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.buyPet (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.getBonusConfig (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.PetSystemController.requester (Runtime property descriptor)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.onLobbyInited (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.getPetSynergyConfig (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.getActivePet (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController._PetSystemController__onPetObjectPresenterLoading (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.selectPetName (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.getActiveEvent (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.selectActivePet (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController.onDisconnected (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetSystemController._PetSystemController__cameraIdle (Runtime class dictionary)
- gui.pet_system.pet_controller.PetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.PetSystemController.isInStorage (Runtime property descriptor)
- gui.pet_system.pet_controller - **IMPORTS** -> pet_system_common.pet_constants (Runtime module namespace reference)
- gui.pet_system.pet_controller.IPetSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.IPetSystemController.storageProxy (Runtime property descriptor)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.IPetSystemController.petProxy (Runtime property descriptor)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.IPetSystemController.commandSender (Runtime property descriptor)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.getStateBehavior (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.getActiveEvent (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.sendFirstClick (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.IPetSystemController.isEnabled (Runtime property descriptor)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.addPetDev (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.onStorageExited (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.onStorageEntered (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.getPetsConfig (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.getAvailableNames (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.showEventView (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.buyPet (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.getBonusConfig (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.IPetSystemController.requester (Runtime property descriptor)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.getActivePet (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.IPetSystemController.petInHangar (Runtime property descriptor)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.selectPetName (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.addSynergyDev (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.selectActivePet (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IPetSystemController.changePet (Runtime class dictionary)
- gui.pet_system.pet_controller.IPetSystemController - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.IPetSystemController.isInStorage (Runtime property descriptor)
- gui.pet_system.pet_controller.PetPromoConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_controller.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- gui.pet_system.pet_controller.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- gui.pet_system.pet_controller.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- gui.pet_system.pet_controller.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- gui.pet_system.pet_controller.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- gui.pet_system.pet_controller.IHangarLoadingController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.pet_system.pet_controller.IHangarLoadingController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IHangarLoadingController.isHangarLoadedAfterLogin (Runtime class dictionary)
- gui.pet_system.pet_controller.IHangarGuiController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.pet_system.pet_controller.IHangarGuiController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IHangarGuiController.IHangarGuiDynamicEconomics (Runtime class dictionary)
- gui.pet_system.pet_controller.IHangarGuiController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IHangarGuiController.IHangarGuiSubSystem (Runtime class dictionary)
- gui.pet_system.pet_controller.IHangarGuiController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IHangarGuiController.IHangarGuiProvidersHolder (Runtime class dictionary)
- gui.pet_system.pet_controller.IHangarGuiController - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.IHangarGuiController.sfController (Runtime property descriptor)
- gui.pet_system.pet_controller.IHangarGuiController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IHangarGuiController.IHangarGuiScaleformController (Runtime class dictionary)
- gui.pet_system.pet_controller.IHangarGuiController - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.pet_system.pet_controller.IHangarGuiController - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.pet_system.pet_controller.PetEventFullscreenWindowState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.pet_system.pet_controller.PetEventFullscreenWindowState - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.pet_system.pet_controller.PetEventFullscreenWindowState - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetEventFullscreenWindowState._PetEventFullscreenWindowState__switchCamera (Runtime class dictionary)
- gui.pet_system.pet_controller.PetEventFullscreenWindowState - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetEventFullscreenWindowState.addNavigationTransition (Runtime class dictionary)
- gui.pet_system.pet_controller.PetEventFullscreenWindowState - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetEventFullscreenWindowState._getEvents (Runtime class dictionary)
- gui.pet_system.pet_controller.PetEventFullscreenWindowState - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetEventFullscreenWindowState._PARENT_CLS (Runtime class dictionary)
- gui.pet_system.pet_controller.PetEventFullscreenWindowState - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetEventFullscreenWindowState._PetEventFullscreenWindowState__onSpaceChanged (Runtime class dictionary)
- gui.pet_system.pet_controller.PetEventFullscreenWindowState - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetEventFullscreenWindowState._onExited (Runtime class dictionary)
- gui.pet_system.pet_controller.PetEventFullscreenWindowState - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetEventFullscreenWindowState._onEntered (Runtime class dictionary)
- gui.pet_system.pet_controller.PetEventOpenProcessor - **INHERITS** -> gui.pet_system.processor.PetSystemProcessor (Runtime class __bases__)
- gui.pet_system.pet_controller.PetEventOpenProcessor - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetEventOpenProcessor._request (Runtime class dictionary)
- gui.pet_system.pet_controller.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_controller.EventManager - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.EventManager.hasAnyListener (Runtime property descriptor)
- gui.pet_system.pet_controller.EventManager - **DECLARES_METHOD** -> gui.pet_system.pet_controller.EventManager.clear (Runtime class dictionary)
- gui.pet_system.pet_controller.EventManager - **DECLARES_METHOD** -> gui.pet_system.pet_controller.EventManager.register (Runtime class dictionary)
- gui.pet_system.pet_controller.PetStateBehavior - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_controller.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.IHangarSpace.space (Runtime property descriptor)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IHangarSpace.init (Runtime class dictionary)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IHangarSpace.destroy (Runtime class dictionary)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.IHangarSpace.isPremium (Runtime property descriptor)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.IHangarSpace.spaceID (Runtime property descriptor)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.IHangarSpace.spacePath (Runtime property descriptor)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.IHangarSpace.inited (Runtime property descriptor)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.pet_system.pet_controller.IHangarSpace - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.pet_system.pet_controller.FirstClickSynergyProcessor - **INHERITS** -> gui.pet_system.processor.PetSystemProcessor (Runtime class __bases__)
- gui.pet_system.pet_controller.FirstClickSynergyProcessor - **DECLARES_METHOD** -> gui.pet_system.pet_controller.FirstClickSynergyProcessor._request (Runtime class dictionary)
- gui.pet_system.pet_controller - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.pet_system.pet_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.pet_system.pet_controller.StoragePrefabProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_controller.StoragePrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_controller.StoragePrefabProxy.setStorageStaticTrigger (Runtime class dictionary)
- gui.pet_system.pet_controller.StoragePrefabProxy - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.StoragePrefabProxy.storageStaticTrigger (Runtime property descriptor)
- gui.pet_system.pet_controller.StoragePrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_controller.StoragePrefabProxy.clear (Runtime class dictionary)
- gui.pet_system.pet_controller.StoragePrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_controller.StoragePrefabProxy.updateClientDiff (Runtime class dictionary)
- gui.pet_system.pet_controller.StoragePrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_controller.StoragePrefabProxy.onServerSettingsChanged (Runtime class dictionary)
- gui.pet_system.pet_controller - **IMPORTS** -> random (Runtime module namespace reference)
- gui.pet_system.pet_controller.PetAchievementAnimation - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_controller.PetSystemGeneralConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_controller.PetSounds - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.pet_system.pet_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.pet_system.pet_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.IItemsCache.items (Runtime property descriptor)
- gui.pet_system.pet_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.pet_system.pet_controller.IItemsCache - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IItemsCache.update (Runtime class dictionary)
- gui.pet_system.pet_controller.IItemsCache - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IItemsCache.fini (Runtime class dictionary)
- gui.pet_system.pet_controller.IItemsCache - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IItemsCache.init (Runtime class dictionary)
- gui.pet_system.pet_controller.IItemsCache - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.update (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.pet_system.pet_controller.ILobbyContext - **DECLARES_METHOD** -> gui.pet_system.pet_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.pet_system.pet_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.pet_system.pet_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.pet_system.pet_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.pet_system.pet_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.pet_system.pet_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.pet_system.pet_controller.IGlobalListener - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.pet_system.pet_controller.IGlobalListener - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.pet_system.pet_controller.IGlobalListener - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.pet_system.pet_controller.IGlobalListener - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.pet_system.pet_controller.PetPrefabProxy - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.pet_system.pet_controller.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetPrefabProxy.getPlaceName (Runtime class dictionary)
- gui.pet_system.pet_controller.PetPrefabProxy - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.PetPrefabProxy.placeName (Runtime property descriptor)
- gui.pet_system.pet_controller.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetPrefabProxy.gotMedal (Runtime class dictionary)
- gui.pet_system.pet_controller.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetPrefabProxy.closeEventScreen (Runtime class dictionary)
- gui.pet_system.pet_controller.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetPrefabProxy.onServerSettingsChanged (Runtime class dictionary)
- gui.pet_system.pet_controller.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetPrefabProxy.triggerAnimation (Runtime class dictionary)
- gui.pet_system.pet_controller.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetPrefabProxy.setPetStaticTrigger (Runtime class dictionary)
- gui.pet_system.pet_controller.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetPrefabProxy.openEventScreen (Runtime class dictionary)
- gui.pet_system.pet_controller.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetPrefabProxy.setSynergyLevel (Runtime class dictionary)
- gui.pet_system.pet_controller.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetPrefabProxy._PetPrefabProxy__onMoveToStorage (Runtime class dictionary)
- gui.pet_system.pet_controller.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetPrefabProxy.login (Runtime class dictionary)
- gui.pet_system.pet_controller.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetPrefabProxy.setPrefabStateName (Runtime class dictionary)
- gui.pet_system.pet_controller.PetPrefabProxy - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.PetPrefabProxy.petSynergyLevel (Runtime property descriptor)
- gui.pet_system.pet_controller.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetPrefabProxy.firstClick (Runtime class dictionary)
- gui.pet_system.pet_controller.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetPrefabProxy.setPlaceName (Runtime class dictionary)
- gui.pet_system.pet_controller.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetPrefabProxy.clear (Runtime class dictionary)
- gui.pet_system.pet_controller.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetPrefabProxy.updateClientDiff (Runtime class dictionary)
- gui.pet_system.pet_controller.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetPrefabProxy.exitStorage (Runtime class dictionary)
- gui.pet_system.pet_controller.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetPrefabProxy.stopMoveToStorage (Runtime class dictionary)
- gui.pet_system.pet_controller.PetPrefabProxy - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.PetPrefabProxy.petStaticTrigger (Runtime property descriptor)
- gui.pet_system.pet_controller.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetPrefabProxy.moveToStorage (Runtime class dictionary)
- gui.pet_system.pet_controller.PetPrefabProxy - **DECLARES_PROPERTY** -> gui.pet_system.pet_controller.PetPrefabProxy.petPrefabState (Runtime property descriptor)
- gui.pet_system.pet_controller.PetPrefabProxy - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetPrefabProxy.cameraIdle (Runtime class dictionary)
- gui.pet_system.pet_controller - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.pet_system.pet_controller.PetStorageObserver - **INHERITS** -> frameworks_common.state_machine.observers.StateIdsObserver (Runtime class __bases__)
- gui.pet_system.pet_controller.PetStorageObserver - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetStorageObserver.onExitState (Runtime class dictionary)
- gui.pet_system.pet_controller.PetStorageObserver - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetStorageObserver.clear (Runtime class dictionary)
- gui.pet_system.pet_controller.PetStorageObserver - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetStorageObserver.onEnterState (Runtime class dictionary)
- gui.pet_system.pet_controller.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.pet_system.pet_controller.IFadingController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.pet_system.pet_controller.IFadingController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IFadingController.hide (Runtime class dictionary)
- gui.pet_system.pet_controller.IFadingController - **DECLARES_METHOD** -> gui.pet_system.pet_controller.IFadingController.show (Runtime class dictionary)
- gui.pet_system.pet_controller.PS_PDATA_KEYS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.pet_system.pet_controller.PetPurchaseProcessor - **INHERITS** -> gui.pet_system.processor.PetSystemProcessor (Runtime class __bases__)
- gui.pet_system.pet_controller.PetPurchaseProcessor - **DECLARES_METHOD** -> gui.pet_system.pet_controller.PetPurchaseProcessor._request (Runtime class dictionary)
- gui.pet_system.pet_controller.PetHangarObject - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_controller.CameraRelatedEvents - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.pet_system.pet_controller - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.pet_system.pet_controller.SynergyItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_controller.SynergyItem - **DECLARES_METHOD** -> gui.pet_system.pet_controller.SynergyItem.isFirstClickSynergyAvailable (Runtime class dictionary)
- gui.pet_system.pet_controller.SynergyItem - **DECLARES_METHOD** -> gui.pet_system.pet_controller.SynergyItem.getSynergyProgression (Runtime class dictionary)
- gui.pet_system.pet_controller.SynergyItem - **DECLARES_METHOD** -> gui.pet_system.pet_controller.SynergyItem.getSynergyLevels (Runtime class dictionary)
- gui.pet_system.pet_controller.SynergyItem - **DECLARES_METHOD** -> gui.pet_system.pet_controller.SynergyItem.getSynergyLevel (Runtime class dictionary)
- gui.pet_system.pet_controller.SynergyItem - **DECLARES_METHOD** -> gui.pet_system.pet_controller.SynergyItem.getSynergyPoints (Runtime class dictionary)
- gui.pet_system.pet_controller.SynergyItem - **DECLARES_METHOD** -> gui.pet_system.pet_controller.SynergyItem.isMaxSynergyLevel (Runtime class dictionary)
- gui.pet_system.pet_controller.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.pet_system.pet_controller.Event - **DECLARES_METHOD** -> gui.pet_system.pet_controller.Event.clear (Runtime class dictionary)