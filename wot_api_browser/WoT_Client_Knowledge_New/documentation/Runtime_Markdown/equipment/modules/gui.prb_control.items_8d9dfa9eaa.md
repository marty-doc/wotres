# gui.prb_control.items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.items
- **Objects:** 75
- **Updated:** 2026-12-02 11:15:44

## Objects

### gui.prb_control.items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/items/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "CTRL_ENTITY_TYPE", 
    "CreationResult", 
    "FUNCTIONAL_FLAG", 
    "FunctionalState", 
    "PREBATTLE_RESTRICTION", 
    "PREBATTLE_TYPE", 
    "PREBATTLE_TYPE_TO_QUEUE_TYPE", 
    "PlayerDecorator", 
    "PlayerPrbInfo", 
    "PlayerUnitInfo", 
    "QUEUE_TYPE", 
    "QUEUE_TYPE_TO_PREBATTLE_TYPE", 
    "ReprInjector", 
    "SelectResult", 
    "ValidationResult", 
    "namedtuple", 
    "prb_items", 
    "prb_seqs", 
    "stronghold_items", 
    "unit_items", 
    "unit_seqs"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.items.CTRL_ENTITY_TYPE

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

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.items.CreationResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SelectResult(creationFlags, initFlags)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "creationFlags", 
    "initFlags"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.items.CreationResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.CreationResult"
}

**Additional Topics:** User Interface

### gui.prb_control.items.CreationResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SelectResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.CreationResult"
}

**Additional Topics:** User Interface

### gui.prb_control.items.CreationResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SelectResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.CreationResult"
}

**Additional Topics:** User Interface

### gui.prb_control.items.CreationResult.creationFlags

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.CreationResult"
}

**Additional Topics:** User Interface

### gui.prb_control.items.CreationResult.initFlags

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.CreationResult"
}

**Additional Topics:** User Interface

### gui.prb_control.items.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.items.FunctionalState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_FunctionalState__getQueueTypeByPrbType", 
    "ctrlTypeID", 
    "doLeaveToAcceptInvite", 
    "entityTypeID", 
    "funcFlags", 
    "funcState", 
    "hasLockedState", 
    "hasModalEntity", 
    "isInLegacy", 
    "isInPreQueue", 
    "isInSpecialPrebattle", 
    "isInUnit", 
    "isIntroMode", 
    "isNavigationDisabled", 
    "isQueueSelected", 
    "isReadyActionSupported", 
    "rosterType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.items.FunctionalState._FunctionalState__getQueueTypeByPrbType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.FunctionalState"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.items.FunctionalState.doLeaveToAcceptInvite

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.FunctionalState"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.items.FunctionalState.isInLegacy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.FunctionalState"
}

**Additional Topics:** User Interface

### gui.prb_control.items.FunctionalState.isInPreQueue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.FunctionalState"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.items.FunctionalState.isInSpecialPrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.FunctionalState"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.FunctionalState.isInUnit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.FunctionalState"
}

**Additional Topics:** User Interface

### gui.prb_control.items.FunctionalState.isNavigationDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.FunctionalState"
}

**Additional Topics:** User Interface

### gui.prb_control.items.FunctionalState.isQueueSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.FunctionalState"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.items.FunctionalState.isReadyActionSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.FunctionalState"
}

**Additional Topics:** User Interface

### gui.prb_control.items.PREBATTLE_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "CREW_NOT_FULL", 
    "HAS_PLAYER_IN_BATTLE", 
    "LIMIT_AMMO", 
    "LIMIT_AT_SPG", 
    "LIMIT_CLASSES", 
    "LIMIT_CLASS_LEVEL", 
    "LIMIT_COMPONENTS", 
    "LIMIT_HEAVY_TANK", 
    "LIMIT_LEVEL", 
    "LIMIT_LIGHT_TANK", 
    "LIMIT_MAX_COUNT", 
    "LIMIT_MAX_OBSERVERS", 
    "LIMIT_MEDIUM_TANK", 
    "LIMIT_MIN_COUNT", 
    "LIMIT_NATIONS", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_SHELLS", 
    "LIMIT_SPG", 
    "LIMIT_TAGS", 
    "LIMIT_TOTAL_LEVEL", 
    "LIMIT_VEHICLES", 
    "PREVIEW_VEHICLE_IS_PRESENT", 
    "SERVER_LIMITS", 
    "TEAM_IS_IN_QUEUE", 
    "TUTORIAL_NOT_FINISHED", 
    "UNDEFINED", 
    "UNIT_NOT_FULL", 
    "UNSUITABLE_VEHICLE_FOR_BATTLE_ROYALE", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CLASS_LIMITS", 
    "VEHICLE_EPIC_ONLY", 
    "VEHICLE_GROUP_IS_NOT_READY", 
    "VEHICLE_GROUP_MIN", 
    "VEHICLE_GROUP_REQUIRED", 
    "VEHICLE_IGR_RENTALS_IS_OVER", 
    "VEHICLE_INVALID_STATES", 
    "VEHICLE_IN_BATTLE", 
    "VEHICLE_IN_PREMIUM_IGR_ONLY", 
    "VEHICLE_NOT_PRESENT", 
    "VEHICLE_NOT_READY", 
    "VEHICLE_NOT_SUPPORTED", 
    "VEHICLE_RENTALS_IS_OVER", 
    "VEHICLE_ROAMING", 
    "VEHICLE_ROTATION_GROUP_LOCKED", 
    "VEHICLE_TELECOM_RENTALS_IS_OVER", 
    "VEHICLE_WILL_BE_UNLOCKED", 
    "VEHICLE_WOT_PLUS_EXCLUSIVE_UNAVAILABLE", 
    "getVehClassRestrictions", 
    "getVehClassTags", 
    "inVehClassLimit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.PREBATTLE_RESTRICTION.getVehClassRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.PREBATTLE_RESTRICTION.getVehClassTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.PREBATTLE_RESTRICTION.inVehClassLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, search)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.PREBATTLE_TYPE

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

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.PlayerDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "isCreator", 
    "isReady"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Python API and Object Model

### gui.prb_control.items.PlayerPrbInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "accID", 
    "badges", 
    "clanAbbrev", 
    "clanDBID", 
    "dbID", 
    "getBadge", 
    "getEnhancementModules", 
    "getEnhancementVisibility", 
    "getFullName", 
    "getVehicle", 
    "group", 
    "igrType", 
    "inBattle", 
    "isCreator", 
    "isCurrentPlayer", 
    "isOffline", 
    "isReady", 
    "isVehicleSpecified", 
    "lobbyContext", 
    "name", 
    "regionCode", 
    "role", 
    "roster", 
    "state", 
    "time", 
    "vehCompDescr", 
    "vehEnhancements"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.items.PlayerPrbInfo.getBadge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerPrbInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.PlayerPrbInfo.getEnhancementModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerPrbInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.PlayerPrbInfo.getEnhancementVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerPrbInfo"
}

**Additional Topics:** Detection and Visibility, User Interface

### gui.prb_control.items.PlayerPrbInfo.getFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerPrbInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.PlayerPrbInfo.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerPrbInfo"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.PlayerPrbInfo.inBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerPrbInfo"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.PlayerPrbInfo.isCurrentPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerPrbInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.PlayerPrbInfo.isOffline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerPrbInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.PlayerPrbInfo.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerPrbInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.PlayerPrbInfo.isVehicleSpecified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerPrbInfo"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.PlayerUnitInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "accID", 
    "accountWTR", 
    "badges", 
    "canAssignToSlot", 
    "clanAbbrev", 
    "clanDBID", 
    "dbID", 
    "extraData", 
    "getAvailableSlots", 
    "getBadge", 
    "getExtraData", 
    "getFullName", 
    "getRegion", 
    "getSlotsToVehicles", 
    "getTimeJoin", 
    "getVehiclesCDs", 
    "getVehiclesToSlot", 
    "getVehiclesToSlots", 
    "hasPremium", 
    "igrType", 
    "isCommander", 
    "isCurrentPlayer", 
    "isFinishAssembling", 
    "isInArena", 
    "isInQueue", 
    "isInSearch", 
    "isInSlot", 
    "isInvite", 
    "isLegionary", 
    "isOffline", 
    "isReady", 
    "itemsCache", 
    "lobbyContext", 
    "name", 
    "rating", 
    "regionCode", 
    "role", 
    "slotIdx", 
    "timeJoin", 
    "unit", 
    "unitMgrID", 
    "vehDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.items.PlayerUnitInfo.canAssignToSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.PlayerUnitInfo.getAvailableSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.PlayerUnitInfo.getBadge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.PlayerUnitInfo.getExtraData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.items.PlayerUnitInfo.getFullName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.PlayerUnitInfo.getRegion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.PlayerUnitInfo.getSlotsToVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.PlayerUnitInfo.getTimeJoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.PlayerUnitInfo.getVehiclesCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.PlayerUnitInfo.getVehiclesToSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.PlayerUnitInfo.getVehiclesToSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.items.PlayerUnitInfo.isCommander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.prb_control.items.PlayerUnitInfo.isCurrentPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.PlayerUnitInfo.isFinishAssembling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.PlayerUnitInfo.isInArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo"
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.items.PlayerUnitInfo.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.items.PlayerUnitInfo.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.PlayerUnitInfo.isInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.items.PlayerUnitInfo.isLegionary

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.PlayerUnitInfo.isOffline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.PlayerUnitInfo"
}

**Additional Topics:** User Interface

### gui.prb_control.items.QUEUE_TYPE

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.items.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.items.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.ReprInjector"
}

**Additional Topics:** User Interface

### gui.prb_control.items.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.ReprInjector"
}

**Additional Topics:** User Interface

### gui.prb_control.items.SelectResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SelectResult(isProcessed, newEntry)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isProcessed", 
    "newEntry"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.prb_control.items.SelectResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.SelectResult"
}

**Additional Topics:** User Interface

### gui.prb_control.items.SelectResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SelectResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.SelectResult"
}

**Additional Topics:** User Interface

### gui.prb_control.items.SelectResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SelectResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.SelectResult"
}

**Additional Topics:** User Interface

### gui.prb_control.items.SelectResult.isProcessed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.SelectResult"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.prb_control.items.SelectResult.newEntry

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.SelectResult"
}

**Additional Topics:** User Interface

### gui.prb_control.items.ValidationResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ValidationResult(isValid, restriction, ctx)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "isValid", 
    "restriction"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.items.ValidationResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.items.ValidationResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ValidationResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.items.ValidationResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ValidationResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.items.ValidationResult.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.items.ValidationResult.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.items.ValidationResult.restriction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.items.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.prb_control.items.PlayerDecorator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items - **IMPORTS** -> gui.prb_control.items.stronghold_items (Runtime module namespace reference)
- gui.prb_control.items.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.items.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.items.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.items.ReprInjector.withParent (Runtime class dictionary)
- gui.prb_control.items.CTRL_ENTITY_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.CreationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.items.CreationResult - **DECLARES_METHOD** -> gui.prb_control.items.CreationResult._make (Runtime class dictionary)
- gui.prb_control.items.CreationResult - **DECLARES_PROPERTY** -> gui.prb_control.items.CreationResult.creationFlags (Runtime property descriptor)
- gui.prb_control.items.CreationResult - **DECLARES_METHOD** -> gui.prb_control.items.CreationResult._replace (Runtime class dictionary)
- gui.prb_control.items.CreationResult - **DECLARES_METHOD** -> gui.prb_control.items.CreationResult._asdict (Runtime class dictionary)
- gui.prb_control.items.CreationResult - **DECLARES_PROPERTY** -> gui.prb_control.items.CreationResult.initFlags (Runtime property descriptor)
- gui.prb_control.items.SelectResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.items.SelectResult - **DECLARES_METHOD** -> gui.prb_control.items.SelectResult._make (Runtime class dictionary)
- gui.prb_control.items.SelectResult - **DECLARES_PROPERTY** -> gui.prb_control.items.SelectResult.isProcessed (Runtime property descriptor)
- gui.prb_control.items.SelectResult - **DECLARES_METHOD** -> gui.prb_control.items.SelectResult._replace (Runtime class dictionary)
- gui.prb_control.items.SelectResult - **DECLARES_METHOD** -> gui.prb_control.items.SelectResult._asdict (Runtime class dictionary)
- gui.prb_control.items.SelectResult - **DECLARES_PROPERTY** -> gui.prb_control.items.SelectResult.newEntry (Runtime property descriptor)
- gui.prb_control.items - **IMPORTS** -> gui.prb_control.items.unit_items (Runtime module namespace reference)
- gui.prb_control.items - **IMPORTS** -> gui.prb_control.items.unit_seqs (Runtime module namespace reference)
- gui.prb_control.items.PREBATTLE_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> gui.prb_control.items.PREBATTLE_RESTRICTION.getVehClassTags (Runtime class dictionary)
- gui.prb_control.items.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> gui.prb_control.items.PREBATTLE_RESTRICTION.getVehClassRestrictions (Runtime class dictionary)
- gui.prb_control.items.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> gui.prb_control.items.PREBATTLE_RESTRICTION.inVehClassLimit (Runtime class dictionary)
- gui.prb_control.items.FunctionalState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.items.FunctionalState.isNavigationDisabled (Runtime class dictionary)
- gui.prb_control.items.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.items.FunctionalState.doLeaveToAcceptInvite (Runtime class dictionary)
- gui.prb_control.items.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.items.FunctionalState.isInLegacy (Runtime class dictionary)
- gui.prb_control.items.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.items.FunctionalState.isInSpecialPrebattle (Runtime class dictionary)
- gui.prb_control.items.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.items.FunctionalState.isQueueSelected (Runtime class dictionary)
- gui.prb_control.items.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.items.FunctionalState.isInUnit (Runtime class dictionary)
- gui.prb_control.items.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.items.FunctionalState.isReadyActionSupported (Runtime class dictionary)
- gui.prb_control.items.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.items.FunctionalState.isInPreQueue (Runtime class dictionary)
- gui.prb_control.items.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.items.FunctionalState._FunctionalState__getQueueTypeByPrbType (Runtime class dictionary)
- gui.prb_control.items.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.items.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.items.ValidationResult.restriction (Runtime property descriptor)
- gui.prb_control.items.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.items.ValidationResult._make (Runtime class dictionary)
- gui.prb_control.items.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.items.ValidationResult.isValid (Runtime property descriptor)
- gui.prb_control.items.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.items.ValidationResult.ctx (Runtime property descriptor)
- gui.prb_control.items.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.items.ValidationResult._replace (Runtime class dictionary)
- gui.prb_control.items.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.items.ValidationResult._asdict (Runtime class dictionary)
- gui.prb_control.items.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.items - **IMPORTS** -> gui.prb_control.items.prb_items (Runtime module namespace reference)
- gui.prb_control.items.PlayerPrbInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerPrbInfo.isReady (Runtime class dictionary)
- gui.prb_control.items.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerPrbInfo.getEnhancementModules (Runtime class dictionary)
- gui.prb_control.items.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerPrbInfo.getBadge (Runtime class dictionary)
- gui.prb_control.items.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerPrbInfo.getVehicle (Runtime class dictionary)
- gui.prb_control.items.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerPrbInfo.isCurrentPlayer (Runtime class dictionary)
- gui.prb_control.items.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerPrbInfo.isOffline (Runtime class dictionary)
- gui.prb_control.items.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerPrbInfo.getEnhancementVisibility (Runtime class dictionary)
- gui.prb_control.items.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerPrbInfo.inBattle (Runtime class dictionary)
- gui.prb_control.items.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerPrbInfo.isVehicleSpecified (Runtime class dictionary)
- gui.prb_control.items.PlayerPrbInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerPrbInfo.getFullName (Runtime class dictionary)
- gui.prb_control.items - **IMPORTS** -> gui.prb_control.items.prb_seqs (Runtime module namespace reference)
- gui.prb_control.items.PlayerUnitInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerUnitInfo.getSlotsToVehicles (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerUnitInfo.getVehiclesCDs (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerUnitInfo.getTimeJoin (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerUnitInfo.getAvailableSlots (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerUnitInfo.isInvite (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerUnitInfo.getBadge (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerUnitInfo.isCurrentPlayer (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerUnitInfo.getVehiclesToSlots (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerUnitInfo.isFinishAssembling (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerUnitInfo.isOffline (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerUnitInfo.isInQueue (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerUnitInfo.isInSearch (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerUnitInfo.canAssignToSlot (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerUnitInfo.getExtraData (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerUnitInfo.isCommander (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerUnitInfo.getFullName (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerUnitInfo.getRegion (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerUnitInfo.isLegionary (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerUnitInfo.isInArena (Runtime class dictionary)
- gui.prb_control.items.PlayerUnitInfo - **DECLARES_METHOD** -> gui.prb_control.items.PlayerUnitInfo.getVehiclesToSlot (Runtime class dictionary)