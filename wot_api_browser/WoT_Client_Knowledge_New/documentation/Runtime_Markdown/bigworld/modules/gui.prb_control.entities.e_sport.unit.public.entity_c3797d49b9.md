# gui.prb_control.entities.e_sport.unit.public.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/gui.prb_control.entities.e_sport.unit.public.entity
- **Objects:** 57
- **Updated:** 2026-12-02 11:15:21

## Objects

### gui.prb_control.entities.e_sport.unit.public.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/e_sport/unit/public/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "DynamicRosterSettings", 
    "ESportActionsValidator", 
    "ESportBrowserEntity", 
    "ESportBrowserEntryPoint", 
    "ESportEntity", 
    "ESportEntryPoint", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PublicBrowserEntity", 
    "PublicBrowserEntryPoint", 
    "PublicDynamicRosterSettings", 
    "PublicEntity", 
    "PublicEntryPoint", 
    "QUEUE_TYPE", 
    "SelectResult", 
    "UNIT_BROWSER_TYPE", 
    "UnitsListRequester", 
    "account_helpers", 
    "g_eventDispatcher"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.DynamicRosterSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_extractSettings"
  ], 
  "bases": [
    "gui.prb_control.items.unit_items.UnitRosterSettings"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.e_sport.unit.public.entity.DynamicRosterSettings._extractSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.DynamicRosterSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.e_sport.unit.public.entity.ESportActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_createLevelsValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.ESportActionsValidator._createLevelsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.ESportActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getUnit", 
    "_loadUnit", 
    "_showWindow", 
    "_unloadUnit", 
    "getIntroType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitBrowserEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity._getUnit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity._loadUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity._showWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity._unloadUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity.getIntroType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitBrowserEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.ESportEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_createActionsHandler"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.ESportEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.ESportEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.ESportEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.PREBATTLE_ACTION_NAME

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.PREBATTLE_TYPE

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "doSelectAction", 
    "fini", 
    "getBrowser", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity.getBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.PublicDynamicRosterSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_extractSettings"
  ], 
  "bases": [
    "gui.prb_control.items.unit_items.DynamicRosterSettings"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.e_sport.unit.public.entity.PublicDynamicRosterSettings._extractSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.PublicDynamicRosterSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_createActionsValidator", 
    "_createRosterSettings", 
    "doSelectAction", 
    "getQueueType", 
    "unit_onUnitPlayerRoleChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.e_sport.unit.entity.ESportEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity._createRosterSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity.unit_onUnitPlayerRoleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.PublicEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.e_sport.unit.entity.ESportEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.QUEUE_TYPE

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.e_sport.unit.public.entity.SelectResult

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.prb_control.entities.e_sport.unit.public.entity.SelectResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.SelectResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SelectResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.SelectResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SelectResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.SelectResult.isProcessed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.prb_control.entities.e_sport.unit.public.entity.SelectResult.newEntry

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.UNIT_BROWSER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "NOT_RATED_UNITS"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_UnitsListRequester__navLeft", 
    "_UnitsListRequester__navRight", 
    "_UnitsListRequester__recenter", 
    "_UnitsListRequester__refresh", 
    "_UnitsListRequester__unitBrowser_onUnitsListReceived", 
    "_UnitsListRequester__unitBrowser_onUnitsListUpdated", 
    "addCacheItem", 
    "getCacheItem", 
    "itemsCache", 
    "removeCacheItem", 
    "request", 
    "setSelectedID", 
    "start", 
    "stop", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "gui.prb_control.entities.base.requester.IPrbListRequester"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester._UnitsListRequester__navLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browser, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester._UnitsListRequester__navRight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browser, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester._UnitsListRequester__recenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browser, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester._UnitsListRequester__refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browser, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester._UnitsListRequester__unitBrowser_onUnitsListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester._UnitsListRequester__unitBrowser_onUnitsListUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.addCacheItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.getCacheItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cfdUnitID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.removeCacheItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cfdUnitID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.setSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitTypeFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.e_sport.unit.public.entity.g_eventDispatcher

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.prb_control.entities.e_sport.unit.public.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.e_sport.unit.public.entity.ESportEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitEntity (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.entity.ESportEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.ESportEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity - **INHERITS** -> gui.prb_control.entities.e_sport.unit.entity.ESportEntity (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity._createRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.PublicEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.ESportEntryPoint - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.entity.ESportActionsValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.entity.ESportActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.ESportActionsValidator._createLevelsValidator (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity - **IMPORTS** -> account_helpers (Runtime module namespace reference)
- gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitBrowserEntity (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity._loadUnit (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity._showWindow (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity.getIntroType (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity._getUnit (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntity._unloadUnit (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.ESportBrowserEntryPoint - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitBrowserEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicEntryPoint - **INHERITS** -> gui.prb_control.entities.e_sport.unit.entity.ESportEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicDynamicRosterSettings - **INHERITS** -> gui.prb_control.items.unit_items.DynamicRosterSettings (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicDynamicRosterSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.PublicDynamicRosterSettings._extractSettings (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.DynamicRosterSettings - **INHERITS** -> gui.prb_control.items.unit_items.UnitRosterSettings (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.entity.DynamicRosterSettings - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.DynamicRosterSettings._extractSettings (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity - **INHERITS** -> gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity.getBrowser (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity.init (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester - **INHERITS** -> gui.prb_control.entities.base.requester.IPrbListRequester (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.removeCacheItem (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.stop (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester._UnitsListRequester__unitBrowser_onUnitsListReceived (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.subscribe (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester._UnitsListRequester__unitBrowser_onUnitsListUpdated (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.unsubscribe (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.getCacheItem (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.addCacheItem (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester._UnitsListRequester__navLeft (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester._UnitsListRequester__navRight (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester._UnitsListRequester__refresh (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester._UnitsListRequester__recenter (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.request (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.start (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.UnitsListRequester.setSelectedID (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.PublicBrowserEntryPoint - **INHERITS** -> gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.entity.SelectResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.public.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.SelectResult._make (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.SelectResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.e_sport.unit.public.entity.SelectResult.isProcessed (Runtime property descriptor)
- gui.prb_control.entities.e_sport.unit.public.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.SelectResult._replace (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.public.entity.SelectResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.public.entity.SelectResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.e_sport.unit.public.entity.SelectResult.newEntry (Runtime property descriptor)
- gui.prb_control.entities.e_sport.unit.public.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)