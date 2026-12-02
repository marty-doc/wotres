# holiday_ops.preview

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.preview
- **Objects:** 55
- **Updated:** 2026-12-02 11:19:51

## Objects

### holiday_ops.preview

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/preview.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "IItemsCache", 
    "REQ_CRITERIA", 
    "_DEFAULT_VEH_ID", 
    "_getVehiclesForStylePreview", 
    "absolute_import", 
    "dependency", 
    "first", 
    "g_currentVehicle", 
    "getSingleVehicleForCustomization", 
    "getVehicleCDForPreview", 
    "getVehicleCDForShopPreview", 
    "viewvalues"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.preview.IItemsCache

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

**Additional Topics:** User Interface

### holiday_ops.preview.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.preview.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.preview.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.IItemsCache"
}

**Additional Topics:** User Interface

### holiday_ops.preview.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.IItemsCache"
}

**Additional Topics:** User Interface

### holiday_ops.preview.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.preview.IItemsCache"
}

**Additional Topics:** User Interface

### holiday_ops.preview.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.IItemsCache"
}

**Additional Topics:** User Interface

### holiday_ops.preview.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.IItemsCache"
}

**Additional Topics:** User Interface

### holiday_ops.preview.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.preview.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### holiday_ops.preview.REQ_CRITERIA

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

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface

### holiday_ops.preview.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface

### holiday_ops.preview.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface

### holiday_ops.preview.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### holiday_ops.preview.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface

### holiday_ops.preview.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.preview.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### holiday_ops.preview.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.preview._DEFAULT_VEH_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6929

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### holiday_ops.preview._getVehiclesForStylePreview

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### holiday_ops.preview.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.preview.g_currentVehicle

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

**Additional Topics:** User Interface, Vehicles

### holiday_ops.preview.getSingleVehicleForCustomization

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (customization)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### holiday_ops.preview.getVehicleCDForPreview

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (style)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.preview.getVehicleCDForShopPreview

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (style)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### holiday_ops.preview.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- holiday_ops.preview - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.preview.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.NONE (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.SHELL (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.SECRET (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.BADGE (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.ALL (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA - **DECLARES_METHOD** -> holiday_ops.preview.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- holiday_ops.preview - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- holiday_ops.preview.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.preview.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.preview.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.preview.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.preview.IItemsCache.items (Runtime property descriptor)
- holiday_ops.preview.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.preview.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.preview.IItemsCache - **DECLARES_METHOD** -> holiday_ops.preview.IItemsCache.update (Runtime class dictionary)
- holiday_ops.preview.IItemsCache - **DECLARES_METHOD** -> holiday_ops.preview.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.preview.IItemsCache - **DECLARES_METHOD** -> holiday_ops.preview.IItemsCache.init (Runtime class dictionary)
- holiday_ops.preview.IItemsCache - **DECLARES_METHOD** -> holiday_ops.preview.IItemsCache.onDisconnected (Runtime class dictionary)