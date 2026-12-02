# gui.impl.lobby.platoon.platoon_config

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.platoon.platoon_config
- **Objects:** 220
- **Updated:** 2026-12-02 11:13:03

## Objects

### gui.impl.lobby.platoon.platoon_config

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/platoon/platoon_config.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "BATTLE_MODE_VEHICLE_TAGS", 
    "BATTLE_MODE_VEH_TAGS_EXCEPT_EPIC", 
    "BattleRoyaleMembersView", 
    "DEFAULT_LAYOUTS_KEY", 
    "EPlatoonLayout", 
    "Enum", 
    "EpicMembersView", 
    "EventMembersView", 
    "MapboxMembersView", 
    "MembersWindow", 
    "PLATOON_VIEW_BY_PRB_TYPE", 
    "PRB_TYPE_TO_SEARCH_VIEW_CONTENT_FACTORY", 
    "PRB_TYPE_TO_WELCOME_VIEW_CONTENT_FACTORY", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PREBATTLE_TYPE_TO_VEH_CRITERIA", 
    "PlatoonLayout", 
    "Position", 
    "PrbEntityInfo", 
    "QUEUE_TYPE", 
    "QUEUE_TYPE_TO_PREBATTLE_ACTION_NAME", 
    "R", 
    "RANDOM_VEHICLE_CRITERIA", 
    "REQ_CRITERIA", 
    "SearchView", 
    "SearchWindow", 
    "SelectionWindow", 
    "SoftException", 
    "SquadInfo", 
    "SquadMembersView", 
    "WelcomeView", 
    "_logger", 
    "addPlatoonLayoutData", 
    "addPlatoonSearchViewByPrbType", 
    "addPlatoonViewByPrbType", 
    "addPlatoonWelcomeViewByPrbType", 
    "addQueueTypeToPrbSquadActionName", 
    "buildCurrentLayouts", 
    "ePlatoonLayouts", 
    "logging", 
    "namedtuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_BattleRoyaleMembersView__battleRoyaleController", 
    "_BattleRoyaleMembersView__sortCurrentUser", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addSubviews", 
    "_getIsVehiclePremium", 
    "_getPlatoonSlotsData", 
    "_getWTRStatus", 
    "_getWindowInfoTooltipHeaderAndBody", 
    "_onFindPlayers", 
    "_prebattleType", 
    "_setHeaderBg"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._BattleRoyaleMembersView__sortCurrentUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._addSubviews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._getIsVehiclePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Store and Purchases

### gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._getWTRStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._getWindowInfoTooltipHeaderAndBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView"
}

### gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._onFindPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._setHeaderBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fileName, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.DEFAULT_LAYOUTS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

default

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.EPlatoonLayout

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "MEMBER", 
    "SEARCH", 
    "WELCOME", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.EPlatoonLayout._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.EPlatoonLayout"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.Enum"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.Enum"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.EpicMembersView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getWindowInfoTooltipHeaderAndBody", 
    "_prebattleType", 
    "_setNoBonusInformation"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.EpicMembersView._getWindowInfoTooltipHeaderAndBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.EpicMembersView"
}

### gui.impl.lobby.platoon.platoon_config.EpicMembersView._setNoBonusInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.EpicMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.EventMembersView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addSubviews", 
    "_getWindowInfoTooltipHeaderAndBody", 
    "_onFindPlayers", 
    "_prebattleType", 
    "_setNoBonusInformation"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.EventMembersView._addSubviews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.EventMembersView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.EventMembersView._getWindowInfoTooltipHeaderAndBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.EventMembersView"
}

### gui.impl.lobby.platoon.platoon_config.EventMembersView._onFindPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.EventMembersView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.EventMembersView._setNoBonusInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.EventMembersView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.MapboxMembersView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addSubviews", 
    "_onFindPlayers", 
    "_prebattleType", 
    "_updateFindPlayersButton"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.MapboxMembersView._addSubviews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.MapboxMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.MapboxMembersView._onFindPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.MapboxMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.MapboxMembersView._updateFindPlayersButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.MapboxMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.MembersWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_MembersWindow__platoonCtrl"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.PREBATTLE_TYPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.PlatoonLayout

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PlatoonLayout(layoutID, windowClass)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "layoutID", 
    "windowClass"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.PlatoonLayout._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.PlatoonLayout"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.PlatoonLayout._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PlatoonLayout object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.PlatoonLayout"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.PlatoonLayout._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PlatoonLayout object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.PlatoonLayout"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.PlatoonLayout.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.PlatoonLayout"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.PlatoonLayout.windowClass

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.PlatoonLayout"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.Position

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Position(x, y)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "x", 
    "y"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.Position._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.Position"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.Position._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Position object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.Position"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.Position._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Position object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.Position"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.Position.x

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.Position"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.Position.y

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.Position"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.PrbEntityInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PrbEntityInfo(queueType, prebattleType)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "prebattleType", 
    "queueType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.platoon_config.PrbEntityInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.PrbEntityInfo"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.PrbEntityInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PrbEntityInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.PrbEntityInfo"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.PrbEntityInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PrbEntityInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.PrbEntityInfo"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.PrbEntityInfo.prebattleType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.PrbEntityInfo"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.platoon_config.PrbEntityInfo.queueType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.PrbEntityInfo"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.platoon.platoon_config.QUEUE_TYPE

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

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.R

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

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### gui.impl.lobby.platoon.platoon_config.RANDOM_VEHICLE_CRITERIA

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.platoon.platoon_config.SearchView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "QUEUE_INFO_UPDATE_TIME", 
    "_SearchView__addListeners", 
    "_SearchView__askForPlayerQueueInfo", 
    "_SearchView__cancelSearch", 
    "_SearchView__initButtons", 
    "_SearchView__onOutsideClick", 
    "_SearchView__onQueueInfoReceived", 
    "_SearchView__platoonCtrl", 
    "_SearchView__removeListeners", 
    "_SearchView__updateEstimatedTime", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_layoutID", 
    "_onLoading", 
    "_setBackgroundImage", 
    "_viewModelClass", 
    "createToolTipContent", 
    "getPrbEntityType", 
    "resetState", 
    "searchTimestamp", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__askForPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__initButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__onOutsideClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__onQueueInfoReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__updateEstimatedTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SearchView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SearchView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SearchView._setBackgroundImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SearchView._viewModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SearchView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SearchView.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SearchView.resetState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SearchView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SearchWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_SearchWindow__platoonCtrl", 
    "_finalize", 
    "_onContentReady", 
    "hide", 
    "popOverModel", 
    "preBattleView", 
    "show"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SearchWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchWindow"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SearchWindow._onContentReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchWindow"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SearchWindow.hide

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchWindow"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SearchWindow.popOverModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchWindow"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SearchWindow.preBattleView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchWindow"
}

### gui.impl.lobby.platoon.platoon_config.SearchWindow.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchWindow"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SelectionWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_SelectionWindow__platoonCtrl", 
    "_finalize", 
    "_onContentReady", 
    "hide", 
    "popOverModel", 
    "preBattleView", 
    "show"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SelectionWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SelectionWindow"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SelectionWindow._onContentReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SelectionWindow"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SelectionWindow.hide

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SelectionWindow"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SelectionWindow.popOverModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SelectionWindow"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SelectionWindow.preBattleView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SelectionWindow"
}

### gui.impl.lobby.platoon.platoon_config.SelectionWindow.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SelectionWindow"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SoftException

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SquadInfo(platoonState, squadManStates, commanderIndex)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "commanderIndex", 
    "platoonState", 
    "squadManStates"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadInfo"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SquadInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadInfo"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SquadInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadInfo"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadInfo.commanderIndex

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadInfo"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadInfo.platoonState

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadInfo"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadInfo.squadManStates

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadInfo"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 78, 
  "attribute_names": [
    "_SquadMembersView__getActionButtonStateVO", 
    "_SquadMembersView__getClientID", 
    "_SquadMembersView__handleSetPrebattleCoolDown", 
    "_SquadMembersView__onAvailableTiersForSearchChanged", 
    "_SquadMembersView__onFocusChange", 
    "_SquadMembersView__onMinimized", 
    "_SquadMembersView__onPlayerSpeaking", 
    "_SquadMembersView__onServerSettingsChange", 
    "_SquadMembersView__onStatusChangedContextMenu", 
    "_SquadMembersView__onUserActionReceived", 
    "_SquadMembersView__onUsersReceived", 
    "_SquadMembersView__setPreBattleCarouselFocus", 
    "_SquadMembersView__setPreBattleCarouselOpened", 
    "_SquadMembersView__updateVoiceChatToggleState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_addSubviewToLayout", 
    "_addSubviews", 
    "_convertSlotLabelData", 
    "_createPremiumBonusModel", 
    "_createXpBonusModel", 
    "_eventsCache", 
    "_finalize", 
    "_getActionButtonStateInfo", 
    "_getEstimatedTimeInQueue", 
    "_getIsVehiclePremium", 
    "_getLayoutStyle", 
    "_getPlatoonSlotsData", 
    "_getTitle", 
    "_getWTRStatus", 
    "_getWindowInfoTooltipHeaderAndBody", 
    "_hasFreeSlot", 
    "_initWindowData", 
    "_initWindowModeSpecificData", 
    "_initialize", 
    "_isCommander", 
    "_itemsCache", 
    "_layoutID", 
    "_lobbyContext", 
    "_onFindPlayers", 
    "_onHidden", 
    "_onInviteFriends", 
    "_onLeavePlatoon", 
    "_onLoading", 
    "_onShown", 
    "_onSwitchReady", 
    "_onToggleMuteAll", 
    "_platoonCtrl", 
    "_prebattleType", 
    "_removeListeners", 
    "_setBonusInformation", 
    "_setHeaderBg", 
    "_setModeSlotSpecificData", 
    "_setNoBonusInformation", 
    "_setPlayerData", 
    "_setVehicleData", 
    "_slotModelClass", 
    "_updateButtons", 
    "_updateFindPlayersButton", 
    "_updateHeader", 
    "_updateMembers", 
    "_updateReadyButton", 
    "_viewModelClass", 
    "bwProto", 
    "createContextMenu", 
    "createPopOverContent", 
    "createToolTipContent", 
    "getPrbEntityType", 
    "getPrebattleType", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__getActionButtonStateVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__getClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__handleSetPrebattleCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onAvailableTiersForSearchChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onFocusChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onMinimized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onPlayerSpeaking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID, isSpeak)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onStatusChangedContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, windowStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, user, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onUsersReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__setPreBattleCarouselFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFocusIn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__setPreBattleCarouselOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isWindowOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__updateVoiceChatToggleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._addSubviewToLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subview)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._addSubviews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._convertSlotLabelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slotLabelArray, slotLabelHtml)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._createPremiumBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, Store and Purchases

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._createXpBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._getActionButtonStateInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._getEstimatedTimeInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._getIsVehiclePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, Vehicles

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._getLayoutStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._getWTRStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._getWindowInfoTooltipHeaderAndBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._initWindowData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._initWindowModeSpecificData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._isCommander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._onFindPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._onInviteFriends

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._onLeavePlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._onSwitchReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._onToggleMuteAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._setBonusInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._setHeaderBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fileName, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._setModeSlotSpecificData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotData, slotModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._setNoBonusInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._setPlayerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accID, isWTREnabled, slotData, playerData, slotModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._setVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotData, slotModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._slotModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._updateButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._updateFindPlayersButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._updateHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._updateMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._updateReadyButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._viewModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView.getPrebattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.SquadMembersView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.WelcomeView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_WelcomeView__lobbyContext", 
    "_WelcomeView__onAvailableTiersForSearchChanged", 
    "_WelcomeView__onCreate", 
    "_WelcomeView__onServerSettingsChange", 
    "_WelcomeView__platoonCtrl", 
    "_WelcomeView__showSettingsCallback", 
    "_WelcomeView__updateFindButton", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_finalize", 
    "_initButtons", 
    "_layoutID", 
    "_onFind", 
    "_onLoading", 
    "_onOutsideClick", 
    "_removeListeners", 
    "_setBattleTypeRelatedProps", 
    "_viewModelClass", 
    "createToolTipContent", 
    "getPrbEntityType", 
    "hideSettings", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.WelcomeView._WelcomeView__onAvailableTiersForSearchChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.WelcomeView._WelcomeView__onCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.WelcomeView._WelcomeView__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.platoon.platoon_config.WelcomeView._WelcomeView__showSettingsCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.platoon_config.WelcomeView._WelcomeView__updateFindButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.WelcomeView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.WelcomeView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.WelcomeView._initButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.WelcomeView._onFind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.WelcomeView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.WelcomeView._onOutsideClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.WelcomeView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.WelcomeView._setBattleTypeRelatedProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.WelcomeView._viewModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.WelcomeView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.WelcomeView.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.WelcomeView.hideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### gui.impl.lobby.platoon.platoon_config.WelcomeView.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.WelcomeView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.addPlatoonLayoutData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbType, layoutsData, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.addPlatoonSearchViewByPrbType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbType, searchView, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.addPlatoonViewByPrbType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbType, platoonView, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.addPlatoonWelcomeViewByPrbType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbType, welcomeView, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.addQueueTypeToPrbSquadActionName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, prbSquadActionName, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.buildCurrentLayouts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbType=default)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.platoon_config.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

## Relationships

- gui.impl.lobby.platoon.platoon_config.SquadInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.SquadInfo - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadInfo._make (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadInfo - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_config.SquadInfo.squadManStates (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.SquadInfo - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_config.SquadInfo.platoonState (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.SquadInfo - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadInfo._replace (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadInfo - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadInfo._asdict (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadInfo - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_config.SquadInfo.commanderIndex (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.EpicMembersView - **INHERITS** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.EpicMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.EpicMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.EpicMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.EpicMembersView._setNoBonusInformation (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.SearchView - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SearchView._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__initButtons (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchView - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_config.SearchView.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__updateEstimatedTime (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SearchView.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__onQueueInfoReceived (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SearchView._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__onOutsideClick (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SearchView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__cancelSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchView - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_config.SearchView._viewModelClass (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SearchView._setBackgroundImage (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__askForPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SearchView.resetState (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.WelcomeView - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_config.WelcomeView.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.WelcomeView._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.WelcomeView._WelcomeView__onAvailableTiersForSearchChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.WelcomeView._initButtons (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.WelcomeView.update (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.WelcomeView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.WelcomeView._addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.WelcomeView.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.WelcomeView.hideSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.WelcomeView._setBattleTypeRelatedProps (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.WelcomeView._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.WelcomeView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.WelcomeView._WelcomeView__onCreate (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_config.WelcomeView._viewModelClass (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.WelcomeView._onFind (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.WelcomeView._WelcomeView__updateFindButton (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.WelcomeView._WelcomeView__showSettingsCallback (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.WelcomeView._onOutsideClick (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.WelcomeView._WelcomeView__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.Position - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.Position - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.Position._make (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.Position - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.Position._replace (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.Position - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.Position._asdict (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.Position - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_config.Position.y (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.Position - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_config.Position.x (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.SearchWindow - **INHERITS** -> gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.SearchWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SearchWindow._onContentReady (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SearchWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchWindow - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_config.SearchWindow.preBattleView (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.SearchWindow - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_config.SearchWindow.popOverModel (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.SearchWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SearchWindow.show (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SearchWindow.hide (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView - **INHERITS** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._addSubviews (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._setHeaderBg (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._BattleRoyaleMembersView__sortCurrentUser (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._getIsVehiclePremium (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._getWTRStatus (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._onFindPlayers (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.Enum - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.Enum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.Enum - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.Enum._convert (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.PrbEntityInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.PrbEntityInfo - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_config.PrbEntityInfo.queueType (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.PrbEntityInfo - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.PrbEntityInfo._make (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.PrbEntityInfo - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_config.PrbEntityInfo.prebattleType (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.PrbEntityInfo - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.PrbEntityInfo._replace (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.PrbEntityInfo - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.PrbEntityInfo._asdict (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.PlatoonLayout - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.PlatoonLayout - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_config.PlatoonLayout.layoutID (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.PlatoonLayout - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.PlatoonLayout._make (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.PlatoonLayout - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.PlatoonLayout._replace (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.PlatoonLayout - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.PlatoonLayout._asdict (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.PlatoonLayout - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_config.PlatoonLayout.windowClass (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._addSubviewToLayout (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._getEstimatedTimeInQueue (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._getWTRStatus (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._getLayoutStyle (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._setNoBonusInformation (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onUserActionReceived (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._onHidden (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._updateHeader (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._onShown (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._updateReadyButton (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onFocusChange (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__handleSetPrebattleCoolDown (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._setPlayerData (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._initWindowData (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._createXpBonusModel (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._initWindowModeSpecificData (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._setModeSlotSpecificData (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._onLeavePlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._convertSlotLabelData (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._viewModelClass (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._isCommander (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._getTitle (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onUsersReceived (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__updateVoiceChatToggleState (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__setPreBattleCarouselOpened (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._onInviteFriends (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._onSwitchReady (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onMinimized (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__setPreBattleCarouselFocus (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._onFindPlayers (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._setBonusInformation (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onStatusChangedContextMenu (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._getActionButtonStateInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__getActionButtonStateVO (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._onToggleMuteAll (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._slotModelClass (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._setVehicleData (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._updateFindPlayersButton (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._updateButtons (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onPlayerSpeaking (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onAvailableTiersForSearchChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._updateMembers (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView.getPrebattleType (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._addSubviews (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._setHeaderBg (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._getIsVehiclePremium (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__getClientID (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._createPremiumBonusModel (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SquadMembersView._getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.platoon.platoon_config.MembersWindow - **INHERITS** -> gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SelectionWindow - **INHERITS** -> gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.SelectionWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SelectionWindow.hide (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SelectionWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SelectionWindow.show (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SelectionWindow - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_config.SelectionWindow.popOverModel (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.SelectionWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SelectionWindow._onContentReady (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SelectionWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.SelectionWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SelectionWindow - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_config.SelectionWindow.preBattleView (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.EventMembersView - **INHERITS** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.EventMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.EventMembersView._addSubviews (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.EventMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.EventMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.EventMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.EventMembersView._onFindPlayers (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.EventMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.EventMembersView._setNoBonusInformation (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.MapboxMembersView - **INHERITS** -> gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.MapboxMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.MapboxMembersView._addSubviews (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.MapboxMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.MapboxMembersView._updateFindPlayersButton (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.MapboxMembersView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.MapboxMembersView._onFindPlayers (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.EPlatoonLayout - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.EPlatoonLayout - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_config.EPlatoonLayout._member_type_ (Runtime class dictionary)