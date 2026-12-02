# gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views
- **Objects:** 82
- **Updated:** 2026-12-02 11:01:54

## Objects

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_views.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "IItemsCache", 
    "R", 
    "REQ_CRITERIA", 
    "SESSION_STATS", 
    "SessionBattleStatsView", 
    "SessionBattleStatsViewMeta", 
    "SessionVehicleStatsView", 
    "SessionVehicleStatsViewMeta", 
    "_VEH_LIST_LEN", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getDeltaAsData", 
    "getNationIcon", 
    "packBattleEfficiencyData", 
    "packLastBattleData", 
    "packTotalData", 
    "text_styles", 
    "toIntegral", 
    "toNiceNumber", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.ARENA_BONUS_TYPE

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

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "BATTLES_TAB", 
    "CURRENT_TAB", 
    "ECONOMIC_BLOCK_VIEW", 
    "ECONOMIC_BLOCK_VIEW_WITHOUT_SPENDING", 
    "ECONOMIC_BLOCK_VIEW_WITH_SPENDING", 
    "IS_NEEDED_SAVE_CURRENT_TAB", 
    "IS_NOT_NEEDED_RESET_STATS_EVERY_DAY", 
    "ONLY_ONCE_HINT_SHOWN_FIELD", 
    "SHOW_AVERAGE_DAMAGE", 
    "SHOW_AVERAGE_FRAGS", 
    "SHOW_AVERAGE_VEHICLE_LEVEL", 
    "SHOW_AVERAGE_XP", 
    "SHOW_BLOCKED_DAMAGE", 
    "SHOW_HELP_DAMAGE", 
    "SHOW_RATIO_DAMAGE", 
    "SHOW_RATIO_KILL", 
    "SHOW_SPOTTED", 
    "SHOW_SURVIVED_RATE", 
    "SHOW_WINS", 
    "SHOW_WIN_RATE", 
    "SHOW_WTR", 
    "VEHICLES_TAB", 
    "getAccountEfficiencyBlock", 
    "getCommonBlock", 
    "getEconomicBlockView", 
    "getEfficiencyBlock", 
    "getImmutableEfficiencyBlockParameters", 
    "getVehiclesEfficiencyBlock"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS.getAccountEfficiencyBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS.getCommonBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS.getEconomicBlockView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS.getEfficiencyBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS.getImmutableEfficiencyBlockParameters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS.getVehiclesEfficiencyBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_SessionBattleStatsView__makeVO", 
    "_SessionBattleStatsView__updateViewHandler", 
    "_dispose", 
    "_populate", 
    "itemsCache", 
    "updateData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SessionBattleStatsViewMeta.SessionBattleStatsViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView._SessionBattleStatsView__makeVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView._SessionBattleStatsView__updateViewHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView.updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setDataS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsViewMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsViewMeta"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_SessionVehicleStatsView__makeVO", 
    "_SessionVehicleStatsView__updateViewHandler", 
    "_dispose", 
    "_populate", 
    "_sortedVehiclesData", 
    "itemsCache", 
    "updateData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SessionVehicleStatsViewMeta.SessionVehicleStatsViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView._SessionVehicleStatsView__makeVO

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView._SessionVehicleStatsView__updateViewHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView._sortedVehiclesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclesSortData, vehiclesData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView.updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setDataS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsViewMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsViewMeta"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views._VEH_LIST_LEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

12

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.getDeltaAsData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (deltaVal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.getNationIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, width, height)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.packBattleEfficiencyData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data, parameters)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.packLastBattleData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.packTotalData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.toIntegral

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.toNiceNumber

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsViewMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsViewMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsViewMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsViewMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView - **INHERITS** -> gui.Scaleform.daapi.view.meta.SessionVehicleStatsViewMeta.SessionVehicleStatsViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView._sortedVehiclesData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView._SessionVehicleStatsView__updateViewHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView.updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView._SessionVehicleStatsView__makeVO (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS.getEfficiencyBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS.getEconomicBlockView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS.getVehiclesEfficiencyBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS.getCommonBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS.getImmutableEfficiencyBlockParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS.getAccountEfficiencyBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView - **INHERITS** -> gui.Scaleform.daapi.view.meta.SessionBattleStatsViewMeta.SessionBattleStatsViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView.updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView._SessionBattleStatsView__updateViewHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView._SessionBattleStatsView__makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)