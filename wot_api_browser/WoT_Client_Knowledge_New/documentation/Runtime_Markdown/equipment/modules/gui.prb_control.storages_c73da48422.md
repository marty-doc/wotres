# gui.prb_control.storages

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.storages
- **Objects:** 62
- **Updated:** 2026-12-02 11:15:49

## Objects

### gui.prb_control.storages

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/storages/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "EventBattlesStorage", 
    "LocalStorage", 
    "MapboxStorage", 
    "MapsTrainingStorage", 
    "PrbStorageDecorator", 
    "RECENT_PRB_STORAGE", 
    "RankedStorage", 
    "RecentPrbStorage", 
    "SoftException", 
    "StrongholdStorage", 
    "TournamentStorage", 
    "TrainingStorage", 
    "WinbackStorage", 
    "_C_NAMES", 
    "_C_TYPE", 
    "_P_NAMES", 
    "_P_TYPE", 
    "_Q_NAMES", 
    "_Q_TYPE", 
    "_makeLegacyName", 
    "_makeUniqueName", 
    "collectAllStorages", 
    "collectPrbStorage", 
    "event_battles_storage", 
    "legacy_storage_getter", 
    "local_storage", 
    "makeQueueName", 
    "mapbox_storage", 
    "maps_training_storage", 
    "prb_storage", 
    "prequeue_storage_getter", 
    "ranked_storage", 
    "registerPrbStorage", 
    "storage_getter", 
    "stronghold_storage", 
    "tournament_storage", 
    "winback_storage"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.storages.EventBattlesStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_GUI_TYPE"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.SessionStorage"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.prb_control.storages.LocalStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "fini", 
    "init", 
    "isModeSelected", 
    "onAvatarBecomePlayer", 
    "release", 
    "suspend", 
    "swap"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.storages.LocalStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.LocalStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.LocalStorage.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.LocalStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.LocalStorage.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.LocalStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.LocalStorage.isModeSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.LocalStorage"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.storages.LocalStorage.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.LocalStorage"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.storages.LocalStorage.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.LocalStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.LocalStorage.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.LocalStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.LocalStorage.swap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.LocalStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.MapboxStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_MapboxStorage__mapboxCtrl", 
    "_determineSelection", 
    "isModeSelected"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.SessionStorage"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.storages.MapboxStorage._determineSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.MapboxStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.MapboxStorage.isModeSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.MapboxStorage"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.storages.MapsTrainingStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_determineSelection", 
    "isModeSelected", 
    "mapsTrainingController"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.SessionStorage"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.storages.MapsTrainingStorage._determineSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.MapsTrainingStorage"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.storages.MapsTrainingStorage.isModeSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.MapsTrainingStorage"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.storages.PrbStorageDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear", 
    "fini", 
    "init", 
    "onAvatarBecomePlayer", 
    "swap"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.LocalStorage"
  ]
}

**Additional Topics:** User Interface, Python API and Object Model

### gui.prb_control.storages.PrbStorageDecorator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.PrbStorageDecorator"
}

**Additional Topics:** User Interface, Python API and Object Model

### gui.prb_control.storages.PrbStorageDecorator.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.PrbStorageDecorator"
}

**Additional Topics:** User Interface, Python API and Object Model

### gui.prb_control.storages.PrbStorageDecorator.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.PrbStorageDecorator"
}

**Additional Topics:** User Interface, Python API and Object Model

### gui.prb_control.storages.PrbStorageDecorator.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.PrbStorageDecorator"
}

**Additional Topics:** Entities and Components, User Interface, Python API and Object Model

### gui.prb_control.storages.PrbStorageDecorator.swap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.PrbStorageDecorator"
}

**Additional Topics:** User Interface, Python API and Object Model

### gui.prb_control.storages.RECENT_PRB_STORAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

recentPrbStorage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.RankedStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_GUI_TYPE"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.SessionStorage"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.storages.RecentPrbStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_queueType", 
    "clear", 
    "isModeSelected", 
    "onAvatarBecomePlayer", 
    "queueType"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.LocalStorage"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.storages.RecentPrbStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.RecentPrbStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.RecentPrbStorage.isModeSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.RecentPrbStorage"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.storages.RecentPrbStorage.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.RecentPrbStorage"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.storages.RecentPrbStorage.queueType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.storages.RecentPrbStorage"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.storages.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.prb_control.storages.StrongholdStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_animationIdx", 
    "clear", 
    "fini", 
    "getActiveAnimationIdx", 
    "setActiveAnimationIdx", 
    "suspend"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.LocalStorage"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.prb_control.storages.StrongholdStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.StrongholdStorage"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.prb_control.storages.StrongholdStorage.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.StrongholdStorage"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.prb_control.storages.StrongholdStorage.getActiveAnimationIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.StrongholdStorage"
}

**Additional Topics:** Animation, Clans and Team Play, User Interface

### gui.prb_control.storages.StrongholdStorage.setActiveAnimationIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, animIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.StrongholdStorage"
}

**Additional Topics:** Animation, Clans and Team Play, User Interface

### gui.prb_control.storages.StrongholdStorage.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.StrongholdStorage"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.prb_control.storages.TournamentStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_animationIdx", 
    "clear", 
    "fini", 
    "getActiveAnimationIdx", 
    "setActiveAnimationIdx", 
    "suspend"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.LocalStorage"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.prb_control.storages.TournamentStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.TournamentStorage"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.prb_control.storages.TournamentStorage.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.TournamentStorage"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.prb_control.storages.TournamentStorage.getActiveAnimationIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.TournamentStorage"
}

**Additional Topics:** Animation, Clans and Team Play, User Interface

### gui.prb_control.storages.TournamentStorage.setActiveAnimationIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, animIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.TournamentStorage"
}

**Additional Topics:** Animation, Clans and Team Play, User Interface

### gui.prb_control.storages.TournamentStorage.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.TournamentStorage"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.prb_control.storages.TrainingStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "arenaGuiType", 
    "clear", 
    "isObserver", 
    "suspend"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.LocalStorage"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.storages.TrainingStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.TrainingStorage"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.storages.TrainingStorage.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.TrainingStorage"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.storages.WinbackStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_WinbackStorage__winbackController", 
    "_determineSelection", 
    "isModeAvailable", 
    "isModeSelected"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.SessionStorage"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.storages.WinbackStorage._determineSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.WinbackStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.WinbackStorage.isModeAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.WinbackStorage"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.storages.WinbackStorage.isModeSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.WinbackStorage"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.storages._C_TYPE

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

**Additional Topics:** User Interface

### gui.prb_control.storages._P_TYPE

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

**Additional Topics:** User Interface

### gui.prb_control.storages._Q_TYPE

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

**Additional Topics:** User Interface

### gui.prb_control.storages._makeLegacyName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (legacyType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.storages._makeUniqueName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctrlName, entityName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.storages.collectAllStorages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.storages.collectPrbStorage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.storages.legacy_storage_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.storages.storage_getter"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.storages.makeQueueName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.storages.prequeue_storage_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.storages.storage_getter"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.storages.registerPrbStorage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, storage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.storages.storage_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

## Relationships

- gui.prb_control.storages.RankedStorage - **INHERITS** -> gui.prb_control.storages.local_storage.SessionStorage (Runtime class __bases__)
- gui.prb_control.storages.prequeue_storage_getter - **INHERITS** -> gui.prb_control.storages.storage_getter (Runtime class __bases__)
- gui.prb_control.storages - **IMPORTS** -> gui.prb_control.storages.ranked_storage (Runtime module namespace reference)
- gui.prb_control.storages - **IMPORTS** -> gui.prb_control.storages.local_storage (Runtime module namespace reference)
- gui.prb_control.storages.PrbStorageDecorator - **INHERITS** -> gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)
- gui.prb_control.storages.PrbStorageDecorator - **DECLARES_METHOD** -> gui.prb_control.storages.PrbStorageDecorator.fini (Runtime class dictionary)
- gui.prb_control.storages.PrbStorageDecorator - **DECLARES_METHOD** -> gui.prb_control.storages.PrbStorageDecorator.onAvatarBecomePlayer (Runtime class dictionary)
- gui.prb_control.storages.PrbStorageDecorator - **DECLARES_METHOD** -> gui.prb_control.storages.PrbStorageDecorator.swap (Runtime class dictionary)
- gui.prb_control.storages.PrbStorageDecorator - **DECLARES_METHOD** -> gui.prb_control.storages.PrbStorageDecorator.clear (Runtime class dictionary)
- gui.prb_control.storages.PrbStorageDecorator - **DECLARES_METHOD** -> gui.prb_control.storages.PrbStorageDecorator.init (Runtime class dictionary)
- gui.prb_control.storages.MapsTrainingStorage - **INHERITS** -> gui.prb_control.storages.local_storage.SessionStorage (Runtime class __bases__)
- gui.prb_control.storages.MapsTrainingStorage - **DECLARES_METHOD** -> gui.prb_control.storages.MapsTrainingStorage.isModeSelected (Runtime class dictionary)
- gui.prb_control.storages.MapsTrainingStorage - **DECLARES_METHOD** -> gui.prb_control.storages.MapsTrainingStorage._determineSelection (Runtime class dictionary)
- gui.prb_control.storages.legacy_storage_getter - **INHERITS** -> gui.prb_control.storages.storage_getter (Runtime class __bases__)
- gui.prb_control.storages - **IMPORTS** -> gui.prb_control.storages.stronghold_storage (Runtime module namespace reference)
- gui.prb_control.storages - **IMPORTS** -> gui.prb_control.storages.event_battles_storage (Runtime module namespace reference)
- gui.prb_control.storages.LocalStorage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.storages.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.LocalStorage.isModeSelected (Runtime class dictionary)
- gui.prb_control.storages.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.LocalStorage.suspend (Runtime class dictionary)
- gui.prb_control.storages.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.LocalStorage.clear (Runtime class dictionary)
- gui.prb_control.storages.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.LocalStorage.init (Runtime class dictionary)
- gui.prb_control.storages.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.LocalStorage.fini (Runtime class dictionary)
- gui.prb_control.storages.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.LocalStorage.onAvatarBecomePlayer (Runtime class dictionary)
- gui.prb_control.storages.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.LocalStorage.swap (Runtime class dictionary)
- gui.prb_control.storages.LocalStorage - **DECLARES_METHOD** -> gui.prb_control.storages.LocalStorage.release (Runtime class dictionary)
- gui.prb_control.storages - **IMPORTS** -> gui.prb_control.storages.maps_training_storage (Runtime module namespace reference)
- gui.prb_control.storages._C_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.storages.MapboxStorage - **INHERITS** -> gui.prb_control.storages.local_storage.SessionStorage (Runtime class __bases__)
- gui.prb_control.storages.MapboxStorage - **DECLARES_METHOD** -> gui.prb_control.storages.MapboxStorage.isModeSelected (Runtime class dictionary)
- gui.prb_control.storages.MapboxStorage - **DECLARES_METHOD** -> gui.prb_control.storages.MapboxStorage._determineSelection (Runtime class dictionary)
- gui.prb_control.storages - **IMPORTS** -> gui.prb_control.storages.mapbox_storage (Runtime module namespace reference)
- gui.prb_control.storages.storage_getter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.storages.StrongholdStorage - **INHERITS** -> gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)
- gui.prb_control.storages.StrongholdStorage - **DECLARES_METHOD** -> gui.prb_control.storages.StrongholdStorage.suspend (Runtime class dictionary)
- gui.prb_control.storages.StrongholdStorage - **DECLARES_METHOD** -> gui.prb_control.storages.StrongholdStorage.setActiveAnimationIdx (Runtime class dictionary)
- gui.prb_control.storages.StrongholdStorage - **DECLARES_METHOD** -> gui.prb_control.storages.StrongholdStorage.clear (Runtime class dictionary)
- gui.prb_control.storages.StrongholdStorage - **DECLARES_METHOD** -> gui.prb_control.storages.StrongholdStorage.fini (Runtime class dictionary)
- gui.prb_control.storages.StrongholdStorage - **DECLARES_METHOD** -> gui.prb_control.storages.StrongholdStorage.getActiveAnimationIdx (Runtime class dictionary)
- gui.prb_control.storages - **IMPORTS** -> gui.prb_control.storages.tournament_storage (Runtime module namespace reference)
- gui.prb_control.storages - **IMPORTS** -> gui.prb_control.storages.prb_storage (Runtime module namespace reference)
- gui.prb_control.storages.RecentPrbStorage - **INHERITS** -> gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)
- gui.prb_control.storages.RecentPrbStorage - **DECLARES_METHOD** -> gui.prb_control.storages.RecentPrbStorage.isModeSelected (Runtime class dictionary)
- gui.prb_control.storages.RecentPrbStorage - **DECLARES_METHOD** -> gui.prb_control.storages.RecentPrbStorage.onAvatarBecomePlayer (Runtime class dictionary)
- gui.prb_control.storages.RecentPrbStorage - **DECLARES_PROPERTY** -> gui.prb_control.storages.RecentPrbStorage.queueType (Runtime property descriptor)
- gui.prb_control.storages.RecentPrbStorage - **DECLARES_METHOD** -> gui.prb_control.storages.RecentPrbStorage.clear (Runtime class dictionary)
- gui.prb_control.storages.TournamentStorage - **INHERITS** -> gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)
- gui.prb_control.storages.TournamentStorage - **DECLARES_METHOD** -> gui.prb_control.storages.TournamentStorage.suspend (Runtime class dictionary)
- gui.prb_control.storages.TournamentStorage - **DECLARES_METHOD** -> gui.prb_control.storages.TournamentStorage.setActiveAnimationIdx (Runtime class dictionary)
- gui.prb_control.storages.TournamentStorage - **DECLARES_METHOD** -> gui.prb_control.storages.TournamentStorage.clear (Runtime class dictionary)
- gui.prb_control.storages.TournamentStorage - **DECLARES_METHOD** -> gui.prb_control.storages.TournamentStorage.fini (Runtime class dictionary)
- gui.prb_control.storages.TournamentStorage - **DECLARES_METHOD** -> gui.prb_control.storages.TournamentStorage.getActiveAnimationIdx (Runtime class dictionary)
- gui.prb_control.storages.EventBattlesStorage - **INHERITS** -> gui.prb_control.storages.local_storage.SessionStorage (Runtime class __bases__)
- gui.prb_control.storages.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.prb_control.storages.TrainingStorage - **INHERITS** -> gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)
- gui.prb_control.storages.TrainingStorage - **DECLARES_METHOD** -> gui.prb_control.storages.TrainingStorage.suspend (Runtime class dictionary)
- gui.prb_control.storages.TrainingStorage - **DECLARES_METHOD** -> gui.prb_control.storages.TrainingStorage.clear (Runtime class dictionary)
- gui.prb_control.storages.WinbackStorage - **INHERITS** -> gui.prb_control.storages.local_storage.SessionStorage (Runtime class __bases__)
- gui.prb_control.storages.WinbackStorage - **DECLARES_METHOD** -> gui.prb_control.storages.WinbackStorage.isModeSelected (Runtime class dictionary)
- gui.prb_control.storages.WinbackStorage - **DECLARES_METHOD** -> gui.prb_control.storages.WinbackStorage.isModeAvailable (Runtime class dictionary)
- gui.prb_control.storages.WinbackStorage - **DECLARES_METHOD** -> gui.prb_control.storages.WinbackStorage._determineSelection (Runtime class dictionary)
- gui.prb_control.storages - **IMPORTS** -> gui.prb_control.storages.winback_storage (Runtime module namespace reference)