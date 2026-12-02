# gui.battle_control.arena_info.squad_finder

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.arena_info.squad_finder
- **Objects:** 65
- **Updated:** 2026-12-02 11:03:55

## Objects

### gui.battle_control.arena_info.squad_finder

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/arena_info/squad_finder.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "BattleRoyaleRoster", 
    "ContinuousNumberingFinder", 
    "EmptySquadFinder", 
    "EpicRoster", 
    "EventRoster", 
    "ISquadFinder", 
    "MapBoxRoster", 
    "SoftException", 
    "SquadRoster", 
    "SquadSizeDescription", 
    "TeamScopeNumberingFinder", 
    "_SquadFinder", 
    "absolute_import", 
    "collectSquadFinder", 
    "createSquadFinder", 
    "defaultdict", 
    "namedtuple", 
    "registerSquadFinder", 
    "settings", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.BattleRoyaleRoster

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.arena_info.squad_finder.BattleRoyaleRoster.LIMITS_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.BattleRoyaleRoster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.arena_info.squad_finder.BattleRoyaleRoster.SLOT_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.BattleRoyaleRoster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_squadIndices", 
    "clear", 
    "findSquadSizes", 
    "findSquads", 
    "getNumberOfSquads"
  ], 
  "bases": [
    "gui.battle_control.arena_info.squad_finder._SquadFinder"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder.findSquadSizes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder.findSquads

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder.getNumberOfSquads

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.EmptySquadFinder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "addVehicleInfo", 
    "clear", 
    "findSquadSizes", 
    "findSquads", 
    "getNumberOfSquadmen", 
    "getNumberOfSquads"
  ], 
  "bases": [
    "gui.battle_control.arena_info.squad_finder.ISquadFinder"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.EmptySquadFinder.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, prebattleID, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.EmptySquadFinder"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.EmptySquadFinder.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.EmptySquadFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.EmptySquadFinder.findSquadSizes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.EmptySquadFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.EmptySquadFinder.findSquads

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.EmptySquadFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.EmptySquadFinder.getNumberOfSquadmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, prebattleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.EmptySquadFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.EmptySquadFinder.getNumberOfSquads

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.EmptySquadFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.EpicRoster

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "MAX_VEHICLES", 
    "MIN_VEHICLES", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.arena_info.squad_finder.EpicRoster.LIMITS_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.EpicRoster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.arena_info.squad_finder.EpicRoster.SLOT_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.EpicRoster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.arena_info.squad_finder.EventRoster

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.battle_control.arena_info.squad_finder.EventRoster.LIMITS_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.EventRoster"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.battle_control.arena_info.squad_finder.EventRoster.SLOT_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.EventRoster"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.battle_control.arena_info.squad_finder.ISquadFinder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "addVehicleInfo", 
    "clear", 
    "findSquadSizes", 
    "findSquads", 
    "getNumberOfSquadmen", 
    "getNumberOfSquads"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.ISquadFinder.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, prebattleID, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.ISquadFinder"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.ISquadFinder.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.ISquadFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.ISquadFinder.findSquadSizes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.ISquadFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.ISquadFinder.findSquads

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.ISquadFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.ISquadFinder.getNumberOfSquadmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, prebattleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.ISquadFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.ISquadFinder.getNumberOfSquads

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.ISquadFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.MapBoxRoster

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.arena_info.squad_finder.MapBoxRoster.LIMITS_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.MapBoxRoster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.arena_info.squad_finder.MapBoxRoster.SLOT_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.MapBoxRoster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.arena_info.squad_finder.SoftException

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.arena_info.squad_finder.SquadRoster

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.arena_info.squad_finder.SquadRoster.LIMITS_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.SquadRoster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.arena_info.squad_finder.SquadRoster.SLOT_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.SquadRoster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.arena_info.squad_finder.SquadSizeDescription

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SquadSizeDescription(teamID, squadID, squadSize)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "squadID", 
    "squadSize", 
    "teamID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.SquadSizeDescription._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.SquadSizeDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.SquadSizeDescription._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SquadSizeDescription object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.SquadSizeDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.SquadSizeDescription._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SquadSizeDescription object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.SquadSizeDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.SquadSizeDescription.squadID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.squad_finder.SquadSizeDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.SquadSizeDescription.squadSize

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.squad_finder.SquadSizeDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.SquadSizeDescription.teamID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.squad_finder.SquadSizeDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_teamsSquadIndices", 
    "clear", 
    "findSquadSizes", 
    "findSquads", 
    "getNumberOfSquads"
  ], 
  "bases": [
    "gui.battle_control.arena_info.squad_finder._SquadFinder"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder.findSquadSizes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder.findSquads

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder.getNumberOfSquads

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder._SquadFinder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_getSquadRange", 
    "_prbStats", 
    "addVehicleInfo", 
    "clear", 
    "findSquadSizes", 
    "findSquads", 
    "getNumberOfSquadmen", 
    "getNumberOfSquads"
  ], 
  "bases": [
    "gui.battle_control.arena_info.squad_finder.ISquadFinder"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder._SquadFinder._getSquadRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder._SquadFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder._SquadFinder.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, prebattleID, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder._SquadFinder"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder._SquadFinder.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder._SquadFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder._SquadFinder.findSquadSizes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder._SquadFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder._SquadFinder.findSquads

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder._SquadFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder._SquadFinder.getNumberOfSquadmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, prebattleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder._SquadFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder._SquadFinder.getNumberOfSquads

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder._SquadFinder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.collectSquadFinder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.createSquadFinder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.arena_info.squad_finder.defaultdict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.registerSquadFinder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, squadFinderClass, rosterClass)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.arena_info.squad_finder.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.battle_control.arena_info.squad_finder.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.battle_control.arena_info.squad_finder.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.battle_control.arena_info.squad_finder.defaultdict - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.defaultdict.copy (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.BattleRoyaleRoster - **INHERITS** -> UnitRoster.BaseUnitRoster (Runtime class __bases__)
- gui.battle_control.arena_info.squad_finder.BattleRoyaleRoster - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.BattleRoyaleRoster.SLOT_TYPE (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.BattleRoyaleRoster - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.BattleRoyaleRoster.LIMITS_TYPE (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.EmptySquadFinder - **INHERITS** -> gui.battle_control.arena_info.squad_finder.ISquadFinder (Runtime class __bases__)
- gui.battle_control.arena_info.squad_finder.EmptySquadFinder - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.EmptySquadFinder.getNumberOfSquads (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.EmptySquadFinder - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.EmptySquadFinder.getNumberOfSquadmen (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.EmptySquadFinder - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.EmptySquadFinder.findSquads (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.EmptySquadFinder - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.EmptySquadFinder.clear (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.EmptySquadFinder - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.EmptySquadFinder.findSquadSizes (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.EmptySquadFinder - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.EmptySquadFinder.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.EpicRoster - **INHERITS** -> UnitRoster.BaseUnitRoster (Runtime class __bases__)
- gui.battle_control.arena_info.squad_finder.EpicRoster - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.EpicRoster.SLOT_TYPE (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.EpicRoster - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.EpicRoster.LIMITS_TYPE (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder._SquadFinder - **INHERITS** -> gui.battle_control.arena_info.squad_finder.ISquadFinder (Runtime class __bases__)
- gui.battle_control.arena_info.squad_finder._SquadFinder - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder._SquadFinder.getNumberOfSquads (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder._SquadFinder - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder._SquadFinder.getNumberOfSquadmen (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder._SquadFinder - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder._SquadFinder.findSquads (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder._SquadFinder - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder._SquadFinder.clear (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder._SquadFinder - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder._SquadFinder.findSquadSizes (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder._SquadFinder - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder._SquadFinder._getSquadRange (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder._SquadFinder - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder._SquadFinder.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.battle_control.arena_info.squad_finder.EventRoster - **INHERITS** -> UnitRoster.BaseUnitRoster (Runtime class __bases__)
- gui.battle_control.arena_info.squad_finder.EventRoster - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.EventRoster.SLOT_TYPE (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.EventRoster - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.EventRoster.LIMITS_TYPE (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.SquadRoster - **INHERITS** -> UnitRoster.BaseUnitRoster (Runtime class __bases__)
- gui.battle_control.arena_info.squad_finder.SquadRoster - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.SquadRoster.SLOT_TYPE (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.SquadRoster - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.SquadRoster.LIMITS_TYPE (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder - **IMPORTS** -> gui.battle_control.arena_info.settings (Runtime module namespace reference)
- gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder - **INHERITS** -> gui.battle_control.arena_info.squad_finder._SquadFinder (Runtime class __bases__)
- gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder.getNumberOfSquads (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder.findSquads (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder.clear (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder.findSquadSizes (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.MapBoxRoster - **INHERITS** -> UnitRoster.BaseUnitRoster (Runtime class __bases__)
- gui.battle_control.arena_info.squad_finder.MapBoxRoster - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.MapBoxRoster.SLOT_TYPE (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.MapBoxRoster - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.MapBoxRoster.LIMITS_TYPE (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.ISquadFinder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.squad_finder.ISquadFinder - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.ISquadFinder.getNumberOfSquads (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.ISquadFinder - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.ISquadFinder.getNumberOfSquadmen (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.ISquadFinder - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.ISquadFinder.findSquads (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.ISquadFinder - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.ISquadFinder.clear (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.ISquadFinder - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.ISquadFinder.findSquadSizes (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.ISquadFinder - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.ISquadFinder.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.SquadSizeDescription - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.arena_info.squad_finder.SquadSizeDescription - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.squad_finder.SquadSizeDescription.squadID (Runtime property descriptor)
- gui.battle_control.arena_info.squad_finder.SquadSizeDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.SquadSizeDescription._make (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.SquadSizeDescription - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.squad_finder.SquadSizeDescription.squadSize (Runtime property descriptor)
- gui.battle_control.arena_info.squad_finder.SquadSizeDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.SquadSizeDescription._replace (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.SquadSizeDescription - **DECLARES_PROPERTY** -> gui.battle_control.arena_info.squad_finder.SquadSizeDescription.teamID (Runtime property descriptor)
- gui.battle_control.arena_info.squad_finder.SquadSizeDescription - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.SquadSizeDescription._asdict (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder - **INHERITS** -> gui.battle_control.arena_info.squad_finder._SquadFinder (Runtime class __bases__)
- gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder.getNumberOfSquads (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder.findSquads (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder.clear (Runtime class dictionary)
- gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder - **DECLARES_METHOD** -> gui.battle_control.arena_info.squad_finder.ContinuousNumberingFinder.findSquadSizes (Runtime class dictionary)