# gui.prb_control.items.stronghold_items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.prb_control.items.stronghold_items
- **Objects:** 74
- **Updated:** 2026-12-02 11:15:46

## Objects

### gui.prb_control.items.stronghold_items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/items/stronghold_items.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ARTILLERY_COMMANDER", 
    "ARTILLERY_STRIKE", 
    "BATTLE_TYPE_SORTIE", 
    "BOOST_TYPE", 
    "HEAVYTRUCKS_TYPE", 
    "HIGH_CAPACITY_TRANSPORT", 
    "INSPIRATION", 
    "INSPIRE_COMMANDER", 
    "LOG_ERROR", 
    "ONE_HOUR", 
    "ONE_MINUTE", 
    "REQUISITION", 
    "REQUISITION_TYPE", 
    "RESERVE_ITEMS", 
    "RESERVE_SORTIE_ORDER", 
    "RESERVE_STRONGHOLD_ORDER", 
    "SUPPORT_ORDER", 
    "SUPPORT_TYPE", 
    "StrongholdData", 
    "StrongholdSettings", 
    "StrongholdUnitStats", 
    "UNIT_ROLE", 
    "UNIT_ROLE_BY_RESERVE_TYPE", 
    "_OldStrongholdDataProxyScheme", 
    "_OldStrongholdDataScheme", 
    "_StrongholdDataScheme", 
    "_logger", 
    "isEnemyBattleIndex", 
    "itertools", 
    "logging", 
    "namedtuple", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.ARTILLERY_COMMANDER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

artillery_commander

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, Crew and Skills, Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.ARTILLERY_STRIKE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ARTILLERY_STRIKE

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.BATTLE_TYPE_SORTIE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

SORTIE

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.BOOST_TYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

BOOST

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.HEAVYTRUCKS_TYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

HEAVYTRUCKS

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.HIGH_CAPACITY_TRANSPORT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

HIGH_CAPACITY_TRANSPORT

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### gui.prb_control.items.stronghold_items.INSPIRATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

INSPIRATION

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.INSPIRE_COMMANDER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

inspiring_commander

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.ONE_HOUR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3600

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.ONE_MINUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.REQUISITION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

REQUISITION

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.REQUISITION_TYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

REQUISITION

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.SUPPORT_TYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

SUPPORT

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.StrongholdData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "StrongholdDataHeader", 
    "StrongholdDataReserve", 
    "StrongholdDataState", 
    "StrongholdDataTimer", 
    "getHeader", 
    "getReadyButtonEnabled", 
    "getReserve", 
    "getState", 
    "getTimer", 
    "setHeader", 
    "setReadyButtonEnabled", 
    "setReserve", 
    "setState", 
    "setTimer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.StrongholdData.StrongholdDataHeader

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.StrongholdData.StrongholdDataReserve

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.StrongholdData.StrongholdDataState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.StrongholdData.StrongholdDataTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.prb_control.items.stronghold_items.StrongholdData.getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.StrongholdData.getReadyButtonEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.StrongholdData.getReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.StrongholdData.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.StrongholdData.getTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.prb_control.items.stronghold_items.StrongholdData.setHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.StrongholdData.setReadyButtonEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.StrongholdData.setReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.StrongholdData.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.StrongholdData.setTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.prb_control.items.stronghold_items.StrongholdSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_StrongholdSettings__makeDiff", 
    "_StrongholdSettings__setData", 
    "_StrongholdSettings__setHeader", 
    "_StrongholdSettings__setReadyButtonEnabled", 
    "_StrongholdSettings__setReserve", 
    "_StrongholdSettings__setState", 
    "_StrongholdSettings__setTimer", 
    "_StrongholdSettings__strongholdDataProxy", 
    "_StrongholdSettings__validateData", 
    "clearSelectedReserves", 
    "fini", 
    "forceCleanData", 
    "getData", 
    "getHeader", 
    "getReserve", 
    "getReserveOrder", 
    "getSlotsInPlayersMatching", 
    "getState", 
    "getTimer", 
    "init", 
    "isFirstBattle", 
    "isPlayersMatchingAvailable", 
    "isSortie", 
    "isStrongholdUnitFreezed", 
    "isValid", 
    "updateData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__makeDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newRawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newRawData, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__setHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__setReadyButtonEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__setReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__setTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Timers and Scheduling

### gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__strongholdDataProxy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__validateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Security and Validation

### gui.prb_control.items.stronghold_items.StrongholdSettings.clearSelectedReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.stronghold_items.StrongholdSettings.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.stronghold_items.StrongholdSettings.forceCleanData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.stronghold_items.StrongholdSettings.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.stronghold_items.StrongholdSettings.getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.stronghold_items.StrongholdSettings.getReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.stronghold_items.StrongholdSettings.getReserveOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.stronghold_items.StrongholdSettings.getSlotsInPlayersMatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.stronghold_items.StrongholdSettings.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.stronghold_items.StrongholdSettings.getTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Timers and Scheduling

### gui.prb_control.items.stronghold_items.StrongholdSettings.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.stronghold_items.StrongholdSettings.isFirstBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.prb_control.items.stronghold_items.StrongholdSettings.isPlayersMatchingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.stronghold_items.StrongholdSettings.isSortie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.stronghold_items.StrongholdSettings.isStrongholdUnitFreezed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.stronghold_items.StrongholdSettings.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.stronghold_items.StrongholdSettings.updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.items.stronghold_items.StrongholdUnitStats

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

UnitStats(readyCount, occupiedSlotsCount, openedSlotsCount, freeSlotsCount, curTotalLevel, levelsSeq, clanMembersInRoster, legionariesInRoster, playersMatchingSlotsCount)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "clanMembersInRoster", 
    "curTotalLevel", 
    "freeSlotsCount", 
    "legionariesInRoster", 
    "levelsSeq", 
    "occupiedSlotsCount", 
    "openedSlotsCount", 
    "playersMatchingSlotsCount", 
    "readyCount"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.prb_control.items.stronghold_items.StrongholdUnitStats._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdUnitStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.StrongholdUnitStats._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new UnitStats object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdUnitStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.StrongholdUnitStats._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new UnitStats object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdUnitStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.StrongholdUnitStats.clanMembersInRoster

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdUnitStats"
}

### gui.prb_control.items.stronghold_items.StrongholdUnitStats.curTotalLevel

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdUnitStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.StrongholdUnitStats.freeSlotsCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdUnitStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.StrongholdUnitStats.legionariesInRoster

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdUnitStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.items.stronghold_items.StrongholdUnitStats.levelsSeq

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdUnitStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.StrongholdUnitStats.occupiedSlotsCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdUnitStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.StrongholdUnitStats.openedSlotsCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdUnitStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.StrongholdUnitStats.playersMatchingSlotsCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdUnitStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.StrongholdUnitStats.readyCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.items.stronghold_items.StrongholdUnitStats"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.UNIT_ROLE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ADD_REMOVE_MEMBERS", 
    "AUTO_SEARCH", 
    "CAN_LEAD", 
    "CAN_USE_BOOST_EQUIPMENTS", 
    "CAN_USE_EXTRA_EQUIPMENTS", 
    "CHANGE_LEADERSHIP", 
    "CHANGE_ROSTER", 
    "COMMANDER_UPDATES", 
    "CREATOR", 
    "DEFAULT", 
    "INVITED", 
    "INVITE_KICK_PLAYERS", 
    "IN_ARENA", 
    "IN_AUTO_SEARCH", 
    "LEGIONARY", 
    "MANAGER", 
    "NON_IDLE", 
    "NO_LEGIONARY_CANDIDATES", 
    "OFFLINE", 
    "PRE_ARENA", 
    "SELF_ONLY", 
    "SELF_UNLOCKED", 
    "SOCIAL_ROLES", 
    "START_STOP_BATTLE"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.prb_control.items.stronghold_items.isEnemyBattleIndex

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (index)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prb_control.items.stronghold_items.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.prb_control.items.stronghold_items.StrongholdSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.stronghold_items.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdSettings.getState (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__setHeader (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdSettings.isValid (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__makeDiff (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdSettings.forceCleanData (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__validateData (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdSettings.fini (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__setData (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__strongholdDataProxy (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdSettings.getReserveOrder (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdSettings.getTimer (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__setReadyButtonEnabled (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__setState (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__setTimer (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdSettings._StrongholdSettings__setReserve (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdSettings.getHeader (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdSettings.getReserve (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdSettings.updateData (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdSettings.init (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdSettings.clearSelectedReserves (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdSettings.isFirstBattle (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdSettings.isStrongholdUnitFreezed (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdSettings.isSortie (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdSettings.getData (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdSettings.getSlotsInPlayersMatching (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdSettings - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdSettings.isPlayersMatchingAvailable (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdUnitStats - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.items.stronghold_items.StrongholdUnitStats - **DECLARES_PROPERTY** -> gui.prb_control.items.stronghold_items.StrongholdUnitStats.openedSlotsCount (Runtime property descriptor)
- gui.prb_control.items.stronghold_items.StrongholdUnitStats - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdUnitStats._make (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdUnitStats - **DECLARES_PROPERTY** -> gui.prb_control.items.stronghold_items.StrongholdUnitStats.legionariesInRoster (Runtime property descriptor)
- gui.prb_control.items.stronghold_items.StrongholdUnitStats - **DECLARES_PROPERTY** -> gui.prb_control.items.stronghold_items.StrongholdUnitStats.curTotalLevel (Runtime property descriptor)
- gui.prb_control.items.stronghold_items.StrongholdUnitStats - **DECLARES_PROPERTY** -> gui.prb_control.items.stronghold_items.StrongholdUnitStats.playersMatchingSlotsCount (Runtime property descriptor)
- gui.prb_control.items.stronghold_items.StrongholdUnitStats - **DECLARES_PROPERTY** -> gui.prb_control.items.stronghold_items.StrongholdUnitStats.freeSlotsCount (Runtime property descriptor)
- gui.prb_control.items.stronghold_items.StrongholdUnitStats - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdUnitStats._replace (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdUnitStats - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdUnitStats._asdict (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdUnitStats - **DECLARES_PROPERTY** -> gui.prb_control.items.stronghold_items.StrongholdUnitStats.readyCount (Runtime property descriptor)
- gui.prb_control.items.stronghold_items.StrongholdUnitStats - **DECLARES_PROPERTY** -> gui.prb_control.items.stronghold_items.StrongholdUnitStats.levelsSeq (Runtime property descriptor)
- gui.prb_control.items.stronghold_items.StrongholdUnitStats - **DECLARES_PROPERTY** -> gui.prb_control.items.stronghold_items.StrongholdUnitStats.clanMembersInRoster (Runtime property descriptor)
- gui.prb_control.items.stronghold_items.StrongholdUnitStats - **DECLARES_PROPERTY** -> gui.prb_control.items.stronghold_items.StrongholdUnitStats.occupiedSlotsCount (Runtime property descriptor)
- gui.prb_control.items.stronghold_items.StrongholdData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.items.stronghold_items.StrongholdData - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdData.setReadyButtonEnabled (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdData - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdData.setTimer (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdData - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdData.StrongholdDataState (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdData - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdData.setReserve (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdData - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdData.getState (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdData - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdData.StrongholdDataTimer (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdData - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdData.getTimer (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdData - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdData.getReadyButtonEnabled (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdData - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdData.setState (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdData - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdData.StrongholdDataHeader (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdData - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdData.StrongholdDataReserve (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdData - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdData.getHeader (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdData - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdData.getReserve (Runtime class dictionary)
- gui.prb_control.items.stronghold_items.StrongholdData - **DECLARES_METHOD** -> gui.prb_control.items.stronghold_items.StrongholdData.setHeader (Runtime class dictionary)
- gui.prb_control.items.stronghold_items - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.prb_control.items.stronghold_items - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.prb_control.items.stronghold_items - **IMPORTS** -> itertools (Runtime module namespace reference)
- gui.prb_control.items.stronghold_items - **IMPORTS** -> typing (Runtime module namespace reference)