# gui.battle_control.arena_info.vos_collections

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.arena_info.vos_collections
- **Objects:** 51
- **Updated:** 2026-12-02 11:03:55

## Objects

### gui.battle_control.arena_info.vos_collections

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/arena_info/vos_collections.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "ActiveVehiclesItemsCollection", 
    "AliveItemsCollection", 
    "AllyItemsCollection", 
    "EPIC_BATTLE_KEYS", 
    "EPIC_RANDOM_KEYS", 
    "EnemyItemsCollection", 
    "EpicRankSortKey", 
    "FragCorrelationSortKey", 
    "RankSortKey", 
    "RankedVehicleInfoSortKey", 
    "RespawnSortKey", 
    "SortKey", 
    "SpawnGroupVehicleInfoSortKey", 
    "SquadmanSpawnGroupVehicleInfoSortKey", 
    "SquadmanVehicleInfoSortKey", 
    "TeamVehiclesInfoCollection", 
    "VehicleInfoSortKey", 
    "VehiclesInfoCollection", 
    "VehiclesItemsCollection", 
    "_Collection", 
    "absolute_import", 
    "cmp", 
    "lmap"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.ActiveVehiclesItemsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_buildSeq"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.vos_collections.ActiveVehiclesItemsCollection._buildSeq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.vos_collections.ActiveVehiclesItemsCollection"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.vos_collections.AliveItemsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_buildSeq", 
    "_collection"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.AliveItemsCollection._buildSeq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.vos_collections.AliveItemsCollection"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.AllyItemsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_buildSeq"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.AllyItemsCollection._buildSeq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.vos_collections.AllyItemsCollection"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.EPIC_BATTLE_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HAS_RESPAWNS", 
    "PHYSICAL_SECTOR", 
    "PLAYER_GROUP", 
    "RANK", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.EPIC_BATTLE_KEYS.getKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (static=True)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.vos_collections.EPIC_BATTLE_KEYS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.EPIC_BATTLE_KEYS.getSortingKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (static=True)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.vos_collections.EPIC_BATTLE_KEYS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.EPIC_RANDOM_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "PLAYER_GROUP", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.EPIC_RANDOM_KEYS.getKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (static=True)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.vos_collections.EPIC_RANDOM_KEYS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.EPIC_RANDOM_KEYS.getSortingKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (static=True)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.vos_collections.EPIC_RANDOM_KEYS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.EnemyItemsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_buildSeq"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.EnemyItemsCollection._buildSeq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.vos_collections.EnemyItemsCollection"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.EpicRankSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.EpicRankSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.vos_collections.EpicRankSortKey"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.FragCorrelationSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.FragCorrelationSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.vos_collections.FragCorrelationSortKey"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.RankSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.RankSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.vos_collections.RankSortKey"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.RankedVehicleInfoSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey"
  ]
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.RankedVehicleInfoSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.vos_collections.RankedVehicleInfoSortKey"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.RespawnSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.RespawnSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.vos_collections.RespawnSortKey"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.SortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.SortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.vos_collections.SortKey"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.SpawnGroupVehicleInfoSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey"
  ]
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.SpawnGroupVehicleInfoSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.vos_collections.SpawnGroupVehicleInfoSortKey"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.SquadmanSpawnGroupVehicleInfoSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_cmp", 
    "prebattleID"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.SpawnGroupVehicleInfoSortKey"
  ]
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.SquadmanSpawnGroupVehicleInfoSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.vos_collections.SquadmanSpawnGroupVehicleInfoSortKey"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.SquadmanVehicleInfoSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_cmp", 
    "prebattleID"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey"
  ]
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.SquadmanVehicleInfoSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.vos_collections.SquadmanVehicleInfoSortKey"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.TeamVehiclesInfoCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_buildSeq", 
    "_team"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections._Collection"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.vos_collections.TeamVehiclesInfoCollection._buildSeq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.vos_collections.TeamVehiclesInfoCollection"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_cmp", 
    "vInfoVO", 
    "vStatsVO"
  ], 
  "bases": [
    "gui.shared.sort_key.SortKey"
  ]
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.VehiclesInfoCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_buildSeq"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections._Collection"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.vos_collections.VehiclesInfoCollection._buildSeq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.vos_collections.VehiclesInfoCollection"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_buildSeq", 
    "_getID"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections._Collection"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection._buildSeq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection._getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.arena_info.vos_collections._Collection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_buildSeq", 
    "_getID", 
    "_sortIfNeed", 
    "_sortKey", 
    "count", 
    "ids", 
    "iterator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections._Collection._buildSeq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.vos_collections._Collection"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections._Collection._getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.vos_collections._Collection"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections._Collection._sortIfNeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seq)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.vos_collections._Collection"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections._Collection.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.vos_collections._Collection"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections._Collection.ids

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.vos_collections._Collection"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections._Collection.iterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.vos_collections._Collection"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.cmp

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.vos_collections.lmap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Maps and Environment

## Relationships

- gui.battle_control.arena_info.vos_collections.EPIC_BATTLE_KEYS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.EPIC_BATTLE_KEYS - **DECLARES_METHOD** -> gui.battle_control.arena_info.vos_collections.EPIC_BATTLE_KEYS.getSortingKeys (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.EPIC_BATTLE_KEYS - **DECLARES_METHOD** -> gui.battle_control.arena_info.vos_collections.EPIC_BATTLE_KEYS.getKeys (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.AliveItemsCollection - **INHERITS** -> gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.AliveItemsCollection - **DECLARES_METHOD** -> gui.battle_control.arena_info.vos_collections.AliveItemsCollection._buildSeq (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection - **INHERITS** -> gui.battle_control.arena_info.vos_collections._Collection (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection - **DECLARES_METHOD** -> gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection._getID (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection - **DECLARES_METHOD** -> gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection._buildSeq (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.RankedVehicleInfoSortKey - **INHERITS** -> gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.RankedVehicleInfoSortKey - **DECLARES_METHOD** -> gui.battle_control.arena_info.vos_collections.RankedVehicleInfoSortKey._cmp (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.SquadmanVehicleInfoSortKey - **INHERITS** -> gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.SquadmanVehicleInfoSortKey - **DECLARES_METHOD** -> gui.battle_control.arena_info.vos_collections.SquadmanVehicleInfoSortKey._cmp (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.EpicRankSortKey - **INHERITS** -> gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.EpicRankSortKey - **DECLARES_METHOD** -> gui.battle_control.arena_info.vos_collections.EpicRankSortKey._cmp (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.FragCorrelationSortKey - **INHERITS** -> gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.FragCorrelationSortKey - **DECLARES_METHOD** -> gui.battle_control.arena_info.vos_collections.FragCorrelationSortKey._cmp (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.AllyItemsCollection - **INHERITS** -> gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.AllyItemsCollection - **DECLARES_METHOD** -> gui.battle_control.arena_info.vos_collections.AllyItemsCollection._buildSeq (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.VehiclesInfoCollection - **INHERITS** -> gui.battle_control.arena_info.vos_collections._Collection (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.VehiclesInfoCollection - **DECLARES_METHOD** -> gui.battle_control.arena_info.vos_collections.VehiclesInfoCollection._buildSeq (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.RankSortKey - **INHERITS** -> gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.RankSortKey - **DECLARES_METHOD** -> gui.battle_control.arena_info.vos_collections.RankSortKey._cmp (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.ActiveVehiclesItemsCollection - **INHERITS** -> gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.ActiveVehiclesItemsCollection - **DECLARES_METHOD** -> gui.battle_control.arena_info.vos_collections.ActiveVehiclesItemsCollection._buildSeq (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.RespawnSortKey - **INHERITS** -> gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.RespawnSortKey - **DECLARES_METHOD** -> gui.battle_control.arena_info.vos_collections.RespawnSortKey._cmp (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.EPIC_RANDOM_KEYS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.EPIC_RANDOM_KEYS - **DECLARES_METHOD** -> gui.battle_control.arena_info.vos_collections.EPIC_RANDOM_KEYS.getSortingKeys (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.EPIC_RANDOM_KEYS - **DECLARES_METHOD** -> gui.battle_control.arena_info.vos_collections.EPIC_RANDOM_KEYS.getKeys (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.SpawnGroupVehicleInfoSortKey - **INHERITS** -> gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.SpawnGroupVehicleInfoSortKey - **DECLARES_METHOD** -> gui.battle_control.arena_info.vos_collections.SpawnGroupVehicleInfoSortKey._cmp (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.EnemyItemsCollection - **INHERITS** -> gui.battle_control.arena_info.vos_collections.VehiclesItemsCollection (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.EnemyItemsCollection - **DECLARES_METHOD** -> gui.battle_control.arena_info.vos_collections.EnemyItemsCollection._buildSeq (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.TeamVehiclesInfoCollection - **INHERITS** -> gui.battle_control.arena_info.vos_collections._Collection (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.TeamVehiclesInfoCollection - **DECLARES_METHOD** -> gui.battle_control.arena_info.vos_collections.TeamVehiclesInfoCollection._buildSeq (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections._Collection - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections._Collection - **DECLARES_METHOD** -> gui.battle_control.arena_info.vos_collections._Collection.count (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections._Collection - **DECLARES_METHOD** -> gui.battle_control.arena_info.vos_collections._Collection._getID (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections._Collection - **DECLARES_METHOD** -> gui.battle_control.arena_info.vos_collections._Collection.iterator (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections._Collection - **DECLARES_METHOD** -> gui.battle_control.arena_info.vos_collections._Collection.ids (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections._Collection - **DECLARES_METHOD** -> gui.battle_control.arena_info.vos_collections._Collection._sortIfNeed (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections._Collection - **DECLARES_METHOD** -> gui.battle_control.arena_info.vos_collections._Collection._buildSeq (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.SortKey - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.SortKey - **DECLARES_METHOD** -> gui.battle_control.arena_info.vos_collections.SortKey._cmp (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.SquadmanSpawnGroupVehicleInfoSortKey - **INHERITS** -> gui.battle_control.arena_info.vos_collections.SpawnGroupVehicleInfoSortKey (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.SquadmanSpawnGroupVehicleInfoSortKey - **DECLARES_METHOD** -> gui.battle_control.arena_info.vos_collections.SquadmanSpawnGroupVehicleInfoSortKey._cmp (Runtime class dictionary)
- gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey - **INHERITS** -> gui.shared.sort_key.SortKey (Runtime class __bases__)
- gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey - **DECLARES_METHOD** -> gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey._cmp (Runtime class dictionary)