# gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay
- **Objects:** 220
- **Updated:** 2026-12-02 11:01:19

## Objects

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_awards_overlay.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "EVENTBOARDS_ALIASES", 
    "EVENT_TYPE", 
    "EventBoardsAwardsOverlay", 
    "EventBoardsAwardsOverlayMeta", 
    "IItemsCache", 
    "QuestsBonusComposer", 
    "REQ_CRITERIA", 
    "RES_ICONS", 
    "TOOLTIPS", 
    "_ms", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "getEventBoardsAwardPacker", 
    "int2roman", 
    "makeFiltersVO", 
    "makeVehicleBasicVO", 
    "sortByFields", 
    "vehicleValueGetter", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EVENTBOARDS_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "AWARD_STRIPE_RENDERER", 
    "BASE_PLAYER_AWARD_RENDERER", 
    "BASE_PLAYER_BATTLE_RENDERER", 
    "EVENTBOARDS_AWARD_RENDERER_ALIAS", 
    "EVENTBOARDS_DETAILS_AWARDS_ALIAS", 
    "EVENTBOARDS_DETAILS_AWARDS_LINKAGE", 
    "EVENTBOARDS_DETAILS_AWARDS_VIEW", 
    "EVENTBOARDS_DETAILS_BATTLE_ALIAS", 
    "EVENTBOARDS_DETAILS_BATTLE_LINKAGE", 
    "EVENTBOARDS_DETAILS_BATTLE_VIEW", 
    "EVENTBOARDS_DETAILS_BROWSER_ALIAS", 
    "EVENTBOARDS_DETAILS_BROWSER_LINKAGE", 
    "EVENTBOARDS_DETAILS_BROWSER_VIEW", 
    "EVENTBOARDS_DETAILS_CONTAINER_VIEW", 
    "EVENTBOARDS_DETAILS_VEHICLES_ALIAS", 
    "EVENTBOARDS_DETAILS_VEHICLES_LINKAGE", 
    "EVENTBOARDS_DETAILS_VEHICLES_VIEW", 
    "RESULT_FILTER_POPOVER_ALIAS", 
    "RESULT_FILTER_POPOVER_VEHICLES_ALIAS", 
    "TOP_PLAYER_AWARD_RENDERER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EVENT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CLASS", 
    "LEVEL", 
    "NATION", 
    "ROLE", 
    "TEAMS", 
    "VEHICLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_EventBoardsAwardsOverlay__onViewLoaded", 
    "_dispose", 
    "_populate", 
    "_setData", 
    "_setVehicle", 
    "changeFilter", 
    "itemsCache", 
    "setOpener"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.EventBoardsAwardsOverlayMeta.EventBoardsAwardsOverlayMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay._EventBoardsAwardsOverlay__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay._setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay._setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay.changeFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay.setOpener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlayMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "as_setDataS", 
    "as_setHeaderS", 
    "as_setVehicleS", 
    "changeFilter"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlayMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlayMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlayMeta.as_setHeaderS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlayMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlayMeta.as_setVehicleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlayMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlayMeta.changeFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlayMeta"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.QuestsBonusComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_packBonus", 
    "_packBonuses", 
    "addFormatter", 
    "getFormattedBonuses", 
    "getPreformattedBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.QuestsBonusComposer._packBonus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.QuestsBonusComposer"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.QuestsBonusComposer._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preformattedBonuses, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.QuestsBonusComposer"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.QuestsBonusComposer.addFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.QuestsBonusComposer"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.QuestsBonusComposer.getFormattedBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.QuestsBonusComposer"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.QuestsBonusComposer.getPreformattedBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.QuestsBonusComposer"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "ANONYMIZER_TEAMSTATS_BODY", 
    "ANONYMIZER_TEAMSTATS_HEADER", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_ATTENTION", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_BODY", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_HEADER", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_ATTENTION", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_BODY", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_HEADER", 
    "AWARDITEM_ABILITYTOKEN_BODY", 
    "AWARDITEM_ABILITYTOKEN_HEADER", 
    "AWARDITEM_ADDITIONAL_BONUSES_BODY", 
    "AWARDITEM_ADDITIONAL_BONUSES_HEADER", 
    "AWARDITEM_ALL_BODY_ENUM", 
    "AWARDITEM_ALL_HEADER_ENUM", 
    "AWARDITEM_ATTENDANCE_REWARD_BODY", 
    "AWARDITEM_ATTENDANCE_REWARD_HEADER", 
    "AWARDITEM_BADGES_BODY", 
    "AWARDITEM_BADGES_HEADER", 
    "AWARDITEM_BATTLETOKEN_DESCRIPTION", 
    "AWARDITEM_BATTLETOKEN_ONE_BODY", 
    "AWARDITEM_BATTLETOKEN_ONE_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_BODY", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_LINE", 
    "AWARDITEM_BATTLE_BONUSES_BODY", 
    "AWARDITEM_BATTLE_BONUSES_HEADER", 
    "AWARDITEM_BERTHS_BODY", 
    "AWARDITEM_BERTHS_HEADER", 
    "AWARDITEM_BPCOIN", 
    "AWARDITEM_BPCOIN_BODY", 
    "AWARDITEM_BPCOIN_HEADER", 
    "AWARDITEM_BPTALER_BODY", 
    "AWARDITEM_BPTALER_HEADER", 
    "AWARDITEM_BRCOIN_BODY", 
    "AWARDITEM_BRCOIN_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_HEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.g_currentVehicle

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

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.getEventBoardsAwardPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.makeFiltersVO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.makeVehicleBasicVO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.sortByFields

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.vehicleValueGetter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, field)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlayMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlayMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlayMeta.changeFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlayMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlayMeta.as_setVehicleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlayMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlayMeta.as_setHeaderS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlayMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlayMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EVENTBOARDS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay - **INHERITS** -> gui.Scaleform.daapi.view.meta.EventBoardsAwardsOverlayMeta.EventBoardsAwardsOverlayMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay._setVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay._EventBoardsAwardsOverlay__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay.changeFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay._setData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EventBoardsAwardsOverlay.setOpener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.EVENT_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.QuestsBonusComposer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.QuestsBonusComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.QuestsBonusComposer._packBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.QuestsBonusComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.QuestsBonusComposer.getFormattedBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.QuestsBonusComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.QuestsBonusComposer.addFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.QuestsBonusComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.QuestsBonusComposer.getPreformattedBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.QuestsBonusComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.QuestsBonusComposer._packBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay.REQ_CRITERIA.BOOSTER (Runtime class dictionary)