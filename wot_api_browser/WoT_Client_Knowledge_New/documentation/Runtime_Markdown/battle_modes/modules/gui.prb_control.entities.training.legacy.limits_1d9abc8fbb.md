# gui.prb_control.entities.training.legacy.limits

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.prb_control.entities.training.legacy.limits
- **Objects:** 41
- **Updated:** 2026-12-02 11:15:37

## Objects

### gui.prb_control.entities.training.legacy.limits

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/training/legacy/limits.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AbstractTeamIsValid", 
    "IItemsCache", 
    "LimitsCollection", 
    "ObserverInTeamIsValid", 
    "PREBATTLE_ACCOUNT_STATE", 
    "PREBATTLE_RESTRICTION", 
    "PREBATTLE_TYPE", 
    "TeamAllPlayersReady", 
    "TeamIsValid", 
    "TeamNoPlayersInBattle", 
    "TrainingLimits", 
    "TrainingVehicleIsValid", 
    "VehicleIsValid", 
    "dependency", 
    "g_currentVehicle", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.AbstractTeamIsValid

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getAccountsInfo"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.ITeamLimit"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.AbstractTeamIsValid._getAccountsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rosters, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.limits.AbstractTeamIsValid"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.training.legacy.limits.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.training.legacy.limits.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.limits.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.limits.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.training.legacy.limits.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.limits.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.limits.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.training.legacy.limits.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.LimitsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_getEntity", 
    "clear", 
    "isMaxCountValid", 
    "isTeamValid", 
    "isTeamsValid", 
    "isVehicleValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.LimitsCollection._getEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.limits.LimitsCollection"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.LimitsCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.limits.LimitsCollection"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.LimitsCollection.isMaxCountValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, assigned)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.limits.LimitsCollection"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.LimitsCollection.isTeamValid

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.limits.LimitsCollection"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.LimitsCollection.isTeamsValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.limits.LimitsCollection"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.LimitsCollection.isVehicleValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.limits.LimitsCollection"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.training.legacy.limits.ObserverInTeamIsValid

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_ObserverInTeamIsValid__isAllObservers", 
    "check", 
    "itemsCache"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.AbstractTeamIsValid"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.training.legacy.limits.ObserverInTeamIsValid._ObserverInTeamIsValid__isAllObservers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, accountsInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.limits.ObserverInTeamIsValid"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.training.legacy.limits.ObserverInTeamIsValid.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rosters, team, teamLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.limits.ObserverInTeamIsValid"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.training.legacy.limits.PREBATTLE_ACCOUNT_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AFK", 
    "IN_BATTLE", 
    "MAIN_STATE_MASK", 
    "NOT_READY", 
    "OFFLINE", 
    "READY", 
    "UNKNOWN"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.PREBATTLE_RESTRICTION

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.PREBATTLE_RESTRICTION.getVehClassRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.limits.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.PREBATTLE_RESTRICTION.getVehClassTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.limits.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.PREBATTLE_RESTRICTION.inVehClassLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, search)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.limits.PREBATTLE_RESTRICTION"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.PREBATTLE_TYPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.TeamAllPlayersReady

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_TeamAllPlayersReady__isPlayerNotReady", 
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.AbstractTeamIsValid"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.TeamAllPlayersReady._TeamAllPlayersReady__isPlayerNotReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.limits.TeamAllPlayersReady"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.TeamAllPlayersReady.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rosters, team, teamLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.limits.TeamAllPlayersReady"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.TeamIsValid

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.AbstractTeamIsValid"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.TeamIsValid.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rosters, team, teamLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.limits.TeamIsValid"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.TeamNoPlayersInBattle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_TeamNoPlayersInBattle__isPlayerInBattle", 
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.ITeamLimit"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.TeamNoPlayersInBattle._TeamNoPlayersInBattle__isPlayerInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.limits.TeamNoPlayersInBattle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.TeamNoPlayersInBattle.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rosters, team, teamLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.limits.TeamNoPlayersInBattle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.TrainingLimits

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.limits.LimitsCollection"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.training.legacy.limits.TrainingVehicleIsValid

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.VehicleIsValid"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.training.legacy.limits.TrainingVehicleIsValid.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.limits.TrainingVehicleIsValid"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.training.legacy.limits.VehicleIsValid

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.IVehicleLimit"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.training.legacy.limits.VehicleIsValid.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.limits.VehicleIsValid"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.training.legacy.limits.g_currentVehicle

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- gui.prb_control.entities.training.legacy.limits.TrainingLimits - **INHERITS** -> gui.prb_control.entities.base.limits.LimitsCollection (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.limits.TeamAllPlayersReady - **INHERITS** -> gui.prb_control.entities.base.limits.AbstractTeamIsValid (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.limits.TeamAllPlayersReady - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.limits.TeamAllPlayersReady._TeamAllPlayersReady__isPlayerNotReady (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.limits.TeamAllPlayersReady - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.limits.TeamAllPlayersReady.check (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.limits - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.prb_control.entities.training.legacy.limits.ObserverInTeamIsValid - **INHERITS** -> gui.prb_control.entities.base.limits.AbstractTeamIsValid (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.limits.ObserverInTeamIsValid - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.limits.ObserverInTeamIsValid.check (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.limits.ObserverInTeamIsValid - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.limits.ObserverInTeamIsValid._ObserverInTeamIsValid__isAllObservers (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.limits.PREBATTLE_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.limits.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.limits.PREBATTLE_RESTRICTION.getVehClassTags (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.limits.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.limits.PREBATTLE_RESTRICTION.getVehClassRestrictions (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.limits.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.limits.PREBATTLE_RESTRICTION.inVehClassLimit (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.limits.TeamIsValid - **INHERITS** -> gui.prb_control.entities.base.limits.AbstractTeamIsValid (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.limits.TeamIsValid - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.limits.TeamIsValid.check (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.limits.TeamNoPlayersInBattle - **INHERITS** -> gui.prb_control.entities.base.limits.ITeamLimit (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.limits.TeamNoPlayersInBattle - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.limits.TeamNoPlayersInBattle._TeamNoPlayersInBattle__isPlayerInBattle (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.limits.TeamNoPlayersInBattle - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.limits.TeamNoPlayersInBattle.check (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.limits.VehicleIsValid - **INHERITS** -> gui.prb_control.entities.base.limits.IVehicleLimit (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.limits.VehicleIsValid - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.limits.VehicleIsValid.check (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.limits - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.training.legacy.limits.LimitsCollection - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.limits.LimitsCollection - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.limits.LimitsCollection.isTeamsValid (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.limits.LimitsCollection - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.limits.LimitsCollection.clear (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.limits.LimitsCollection - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.limits.LimitsCollection.isVehicleValid (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.limits.LimitsCollection - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.limits.LimitsCollection._getEntity (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.limits.LimitsCollection - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.limits.LimitsCollection.isTeamValid (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.limits.LimitsCollection - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.limits.LimitsCollection.isMaxCountValid (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.limits.AbstractTeamIsValid - **INHERITS** -> gui.prb_control.entities.base.limits.ITeamLimit (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.limits.AbstractTeamIsValid - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.limits.AbstractTeamIsValid._getAccountsInfo (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.limits.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.limits.IItemsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.training.legacy.limits.IItemsCache.waitForSync (Runtime property descriptor)
- gui.prb_control.entities.training.legacy.limits.IItemsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.training.legacy.limits.IItemsCache.items (Runtime property descriptor)
- gui.prb_control.entities.training.legacy.limits.IItemsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.training.legacy.limits.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.prb_control.entities.training.legacy.limits.IItemsCache - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.limits.IItemsCache.update (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.limits.IItemsCache - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.limits.IItemsCache.fini (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.limits.IItemsCache - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.limits.IItemsCache.init (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.limits.IItemsCache - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.limits.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.limits.TrainingVehicleIsValid - **INHERITS** -> gui.prb_control.entities.base.limits.VehicleIsValid (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.limits.TrainingVehicleIsValid - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.limits.TrainingVehicleIsValid.check (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.limits - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)