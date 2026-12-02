# gui.shared.compat_vehicles_cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.compat_vehicles_cache
- **Objects:** 62
- **Updated:** 2026-12-02 11:16:24

## Objects

### gui.shared.compat_vehicles_cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/compat_vehicles_cache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CompatVehiclesCache", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "REQ_CRITERIA", 
    "absolute_import", 
    "defaultdict", 
    "getItemsByType", 
    "itervalues", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.CompatVehiclesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_COMPAT_TYPES", 
    "_CompatVehiclesCache__addCacheForVehicle", 
    "_CompatVehiclesCache__compatCache", 
    "_CompatVehiclesCache__fittedCache", 
    "_CompatVehiclesCache__invVehicles", 
    "_CompatVehiclesCache__invalidateCompatCache", 
    "_CompatVehiclesCache__invalidateFittedCache", 
    "_CompatVehiclesCache__removeCacheForVehicle", 
    "_FITTED_TYPES", 
    "clear", 
    "getCompatCache", 
    "getFittedCache", 
    "invalidateData", 
    "invalidateFullData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.CompatVehiclesCache._CompatVehiclesCache__addCacheForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, collectItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.CompatVehiclesCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.CompatVehiclesCache._CompatVehiclesCache__invalidateCompatCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, addedVehicle, removedVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.CompatVehiclesCache"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.shared.compat_vehicles_cache.CompatVehiclesCache._CompatVehiclesCache__invalidateFittedCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.CompatVehiclesCache"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.shared.compat_vehicles_cache.CompatVehiclesCache._CompatVehiclesCache__removeCacheForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleIntCD, collectItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.CompatVehiclesCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.CompatVehiclesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.CompatVehiclesCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.CompatVehiclesCache.getCompatCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.CompatVehiclesCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.CompatVehiclesCache.getFittedCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.CompatVehiclesCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.CompatVehiclesCache.invalidateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, invalidItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.CompatVehiclesCache"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.shared.compat_vehicles_cache.CompatVehiclesCache.invalidateFullData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.CompatVehiclesCache"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.shared.compat_vehicles_cache.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.IItemsCache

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.compat_vehicles_cache.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.compat_vehicles_cache.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.compat_vehicles_cache.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.defaultdict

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

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.shared.compat_vehicles_cache.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.compat_vehicles_cache.defaultdict"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.getItemsByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemType, proxy)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.compat_vehicles_cache.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.shared.compat_vehicles_cache.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.compat_vehicles_cache.defaultdict - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.defaultdict.copy (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.CompatVehiclesCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.compat_vehicles_cache.CompatVehiclesCache - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.CompatVehiclesCache._CompatVehiclesCache__addCacheForVehicle (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.CompatVehiclesCache - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.CompatVehiclesCache.clear (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.CompatVehiclesCache - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.CompatVehiclesCache.getFittedCache (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.CompatVehiclesCache - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.CompatVehiclesCache.invalidateFullData (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.CompatVehiclesCache - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.CompatVehiclesCache._CompatVehiclesCache__invalidateFittedCache (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.CompatVehiclesCache - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.CompatVehiclesCache._CompatVehiclesCache__removeCacheForVehicle (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.CompatVehiclesCache - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.CompatVehiclesCache.getCompatCache (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.CompatVehiclesCache - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.CompatVehiclesCache._CompatVehiclesCache__invalidateCompatCache (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.CompatVehiclesCache - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.CompatVehiclesCache.invalidateData (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.compat_vehicles_cache.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.compat_vehicles_cache.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.compat_vehicles_cache.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.compat_vehicles_cache.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.compat_vehicles_cache.IItemsCache.items (Runtime property descriptor)
- gui.shared.compat_vehicles_cache.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.compat_vehicles_cache.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.compat_vehicles_cache.IItemsCache - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.IItemsCache.update (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.IItemsCache - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.IItemsCache.fini (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.IItemsCache - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.IItemsCache.init (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.IItemsCache - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.compat_vehicles_cache - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.compat_vehicles_cache.REQ_CRITERIA.BOOSTER (Runtime class dictionary)