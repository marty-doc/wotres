# last_stand.gui.impl.lobby.tank_setup.array_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.tank_setup.array_provider
- **Objects:** 53
- **Updated:** 2026-12-02 11:21:00

## Objects

### last_stand.gui.impl.lobby.tank_setup.array_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/tank_setup/array_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ConsumableDeviceProvider", 
    "LSConsumableProvider", 
    "R", 
    "REQ_CRITERIA", 
    "absolute_import", 
    "backport"
  ]
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ConsumableDeviceProvider__fillDescription", 
    "_fillHighlights", 
    "_getEquipment", 
    "_getItemCriteria", 
    "_getItemTypeID", 
    "_mayInstall", 
    "createSlot", 
    "getItemViewModel", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider"
  ]
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider._ConsumableDeviceProvider__fillDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider"
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider._fillHighlights

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider"
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider._getEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider"
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider._getItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider"
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider._getItemTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider"
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider._mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider"
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider.createSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider"
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider.getItemViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider.updateSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider"
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.LSConsumableProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "EXCLUDE_TAGS", 
    "INCLUDE_TAGS", 
    "_getItemCriteria", 
    "createSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider"
  ]
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.LSConsumableProvider._getItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.LSConsumableProvider"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.LSConsumableProvider.createSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.LSConsumableProvider"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA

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

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

**Additional Topics:** Vehicles, User Interface

## Relationships

- last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider (Runtime class __bases__)
- last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider.getItemViewModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider.createSlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider._getEquipment (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider._getItemCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider._fillHighlights (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider._mayInstall (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider._getItemTypeID (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider._ConsumableDeviceProvider__fillDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider.updateSlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.impl.lobby.tank_setup.array_provider.LSConsumableProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider (Runtime class __bases__)
- last_stand.gui.impl.lobby.tank_setup.array_provider.LSConsumableProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.LSConsumableProvider._getItemCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.LSConsumableProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.LSConsumableProvider.createSlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.NONE (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.SHELL (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.SECRET (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.BADGE (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.ALL (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.BOOSTER (Runtime class dictionary)