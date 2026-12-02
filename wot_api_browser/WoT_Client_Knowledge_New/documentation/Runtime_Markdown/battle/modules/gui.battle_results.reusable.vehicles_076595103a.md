# gui.battle_results.reusable.vehicles

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.reusable.vehicles
- **Objects:** 47
- **Updated:** 2026-12-02 11:04:41

## Objects

### gui.battle_results.reusable.vehicles

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/reusable/vehicles.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "DEATH_REASON_ALIVE", 
    "IItemsCache", 
    "ReusableInfoFactory", 
    "VehiclesInfo", 
    "_VehicleShortInfo", 
    "_getVehiclesGenerator", 
    "defaultdict", 
    "dependency", 
    "namedtuple", 
    "shared", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.DEATH_REASON_ALIVE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.vehicles.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.vehicles.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.vehicles.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.ReusableInfoFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "Keys", 
    "_ReusableInfoFactory__default", 
    "_ReusableInfoFactory__getForBonusType", 
    "_ReusableInfoFactory__infoForBonusType", 
    "addForBonusType", 
    "avatarInfoForBonusType", 
    "avatarsInfoForBonusType", 
    "commonInfoForBonusType", 
    "fairplayViolationForBonusType", 
    "personalInfoForBonusType", 
    "playerInfoForBonusType", 
    "playersInfoForBonusType", 
    "setDefaults", 
    "squadBonusInfoForBonusType", 
    "teamBasesInfoForBonusType", 
    "vehicleDetailedInfoForBonusType", 
    "vehicleSummarizeInfoForBonusType", 
    "vehiclesInfoForBonusType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.Keys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.ReusableInfoFactory._ReusableInfoFactory__getForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.addForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType, key, infoCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.avatarInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.avatarsInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.commonInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.fairplayViolationForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.personalInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.playerInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.playersInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.setDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, defaults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.squadBonusInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.teamBasesInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.vehicleDetailedInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.vehicleSummarizeInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.ReusableInfoFactory.vehiclesInfoForBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles.ReusableInfoFactory"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.VehiclesInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_VehiclesInfo__accountToVehicleID", 
    "_VehiclesInfo__bonusType", 
    "_VehiclesInfo__details", 
    "_VehiclesInfo__getVehicleSummarize", 
    "_VehiclesInfo__vehicleToAccountID", 
    "_VehiclesInfo__vehicles", 
    "getAIBotVehicleSummarizeInfo", 
    "getAccountDBID", 
    "getVehicleID", 
    "getVehicleInfo", 
    "getVehicleSummarizeInfo", 
    "itemsCache"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared.UnpackedInfo"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.VehiclesInfo._VehiclesInfo__getVehicleSummarize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, player, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles.VehiclesInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.VehiclesInfo.getAIBotVehicleSummarizeInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, player, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles.VehiclesInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.VehiclesInfo.getAccountDBID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles.VehiclesInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.VehiclesInfo.getVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles.VehiclesInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.vehicles.VehiclesInfo.getVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles.VehiclesInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.vehicles.VehiclesInfo.getVehicleSummarizeInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles.VehiclesInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles._VehicleShortInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ShortVehicleInfo(intCD, team, accountDBID, deathReason, isTeamKiller)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "accountDBID", 
    "deathReason", 
    "intCD", 
    "isTeamKiller", 
    "team"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.vehicles._VehicleShortInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles._VehicleShortInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles._VehicleShortInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ShortVehicleInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles._VehicleShortInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.vehicles._VehicleShortInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ShortVehicleInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles._VehicleShortInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.battle_results.reusable.vehicles._VehicleShortInfo.accountDBID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.vehicles._VehicleShortInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles._VehicleShortInfo.deathReason

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.vehicles._VehicleShortInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles._VehicleShortInfo.intCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.vehicles._VehicleShortInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles._VehicleShortInfo.isTeamKiller

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.vehicles._VehicleShortInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles._VehicleShortInfo.team

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.vehicles._VehicleShortInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles._getVehiclesGenerator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicles)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.defaultdict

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.reusable.vehicles.defaultdict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.reusable.vehicles.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- gui.battle_results.reusable.vehicles.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.battle_results.reusable.vehicles.defaultdict - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles.defaultdict.copy (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.VehiclesInfo - **INHERITS** -> gui.battle_results.reusable.shared.UnpackedInfo (Runtime class __bases__)
- gui.battle_results.reusable.vehicles.VehiclesInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles.VehiclesInfo.getVehicleSummarizeInfo (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.VehiclesInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles.VehiclesInfo.getVehicleInfo (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.VehiclesInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles.VehiclesInfo._VehiclesInfo__getVehicleSummarize (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.VehiclesInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles.VehiclesInfo.getAccountDBID (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.VehiclesInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles.VehiclesInfo.getAIBotVehicleSummarizeInfo (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.VehiclesInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles.VehiclesInfo.getVehicleID (Runtime class dictionary)
- gui.battle_results.reusable.vehicles - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles.ReusableInfoFactory.playersInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles.ReusableInfoFactory.vehiclesInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles.ReusableInfoFactory._ReusableInfoFactory__getForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles.ReusableInfoFactory.fairplayViolationForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles.ReusableInfoFactory.squadBonusInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles.ReusableInfoFactory.vehicleSummarizeInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles.ReusableInfoFactory.avatarsInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles.ReusableInfoFactory.setDefaults (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles.ReusableInfoFactory.commonInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles.ReusableInfoFactory.Keys (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles.ReusableInfoFactory.playerInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles.ReusableInfoFactory.addForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles.ReusableInfoFactory.avatarInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles.ReusableInfoFactory.personalInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles.ReusableInfoFactory.teamBasesInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.ReusableInfoFactory - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles.ReusableInfoFactory.vehicleDetailedInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.vehicles - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.battle_results.reusable.vehicles - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_results.reusable.vehicles.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.battle_results.reusable.vehicles.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_results.reusable.vehicles.IItemsCache.waitForSync (Runtime property descriptor)
- gui.battle_results.reusable.vehicles.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_results.reusable.vehicles.IItemsCache.items (Runtime property descriptor)
- gui.battle_results.reusable.vehicles.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_results.reusable.vehicles.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.battle_results.reusable.vehicles.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles.IItemsCache.update (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles.IItemsCache.fini (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles.IItemsCache.init (Runtime class dictionary)
- gui.battle_results.reusable.vehicles.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.battle_results.reusable.vehicles._VehicleShortInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.reusable.vehicles._VehicleShortInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles._VehicleShortInfo._make (Runtime class dictionary)
- gui.battle_results.reusable.vehicles._VehicleShortInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.vehicles._VehicleShortInfo.accountDBID (Runtime property descriptor)
- gui.battle_results.reusable.vehicles._VehicleShortInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles._VehicleShortInfo._replace (Runtime class dictionary)
- gui.battle_results.reusable.vehicles._VehicleShortInfo - **DECLARES_METHOD** -> gui.battle_results.reusable.vehicles._VehicleShortInfo._asdict (Runtime class dictionary)
- gui.battle_results.reusable.vehicles._VehicleShortInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.vehicles._VehicleShortInfo.isTeamKiller (Runtime property descriptor)
- gui.battle_results.reusable.vehicles._VehicleShortInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.vehicles._VehicleShortInfo.intCD (Runtime property descriptor)
- gui.battle_results.reusable.vehicles._VehicleShortInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.vehicles._VehicleShortInfo.deathReason (Runtime property descriptor)
- gui.battle_results.reusable.vehicles._VehicleShortInfo - **DECLARES_PROPERTY** -> gui.battle_results.reusable.vehicles._VehicleShortInfo.team (Runtime property descriptor)
- gui.battle_results.reusable.vehicles - **IMPORTS** -> gui.battle_results.reusable.shared (Runtime module namespace reference)