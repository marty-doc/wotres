# gui.shared.gui_items.gui_item

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.gui_item
- **Objects:** 52
- **Updated:** 2026-12-02 11:16:45

## Objects

### gui.shared.gui_items.gui_item

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/gui_item.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "GUIItem", 
    "HasIntCD", 
    "HasStrCD", 
    "IGuiItemsFactory", 
    "ITEM_TYPE_NAMES", 
    "R", 
    "SoftException", 
    "absolute_import", 
    "backport", 
    "cmp", 
    "dependency", 
    "nationSortKeyByIndex", 
    "nations", 
    "total_ordering", 
    "typing", 
    "vehicles"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.GUIItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_compare", 
    "_intCD", 
    "_strCD", 
    "innationID", 
    "intCD", 
    "intCDO", 
    "itemTypeID", 
    "itemTypeName", 
    "itemsFactory", 
    "nationID", 
    "nationName", 
    "nationUserName", 
    "strCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.GUIItem._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.GUIItem.innationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.GUIItem.intCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.GUIItem.intCDO

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.GUIItem.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.gui_item.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.GUIItem.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.GUIItem.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.GUIItem.nationName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.GUIItem.nationUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.GUIItem.strCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.HasIntCD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_HasIntCD__compare", 
    "_parseIntCompDescr", 
    "innationID", 
    "intCD", 
    "intCompactDescr", 
    "itemTypeID", 
    "itemTypeName", 
    "nationID", 
    "nationName", 
    "nationUserName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.HasIntCD._HasIntCD__compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item.HasIntCD"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.HasIntCD._parseIntCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCompactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item.HasIntCD"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.HasIntCD.intCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item.HasIntCD"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.HasIntCD.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item.HasIntCD"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.HasIntCD.nationName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item.HasIntCD"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.HasIntCD.nationUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item.HasIntCD"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.HasStrCD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "strCD", 
    "strCompactDescr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.HasStrCD.strCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item.HasStrCD"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.IGuiItemsFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCustomization", 
    "createEquipment", 
    "createGuiItem", 
    "createGuiItemFromCompactDescr", 
    "createGuiItemsOfSameType", 
    "createLootBox", 
    "createModuleMechanicItem", 
    "createOptionalDevice", 
    "createOutfit", 
    "createShell", 
    "createTankman", 
    "createTankmanDossier", 
    "createVehPostProgression", 
    "createVehicle", 
    "createVehicleChassis", 
    "createVehicleDossier", 
    "createVehicleEngine", 
    "createVehicleFuelTank", 
    "createVehicleGun", 
    "createVehicleMechanicItem", 
    "createVehicleRadio", 
    "createVehicleTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.IGuiItemsFactory.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.IGuiItemsFactory.createAccountDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.IGuiItemsFactory.createBadge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.IGuiItemsFactory.createCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item.IGuiItemsFactory"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.gui_items.gui_item.IGuiItemsFactory.createEquipment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.IGuiItemsFactory.createGuiItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.IGuiItemsFactory.createGuiItemFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.IGuiItemsFactory.createGuiItemsOfSameType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.IGuiItemsFactory.createLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBoxID, lootBoxConfig, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.IGuiItemsFactory.createModuleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, itemType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.IGuiItemsFactory.createOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item.IGuiItemsFactory"
}

### gui.shared.gui_items.gui_item.IGuiItemsFactory.createOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item.IGuiItemsFactory"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.IGuiItemsFactory.createShell

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item.IGuiItemsFactory"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.gui_items.gui_item.IGuiItemsFactory.createTankman

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.gui_item.IGuiItemsFactory.createTankmanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.gui_item.IGuiItemsFactory.createVehPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, state, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.gui_item.IGuiItemsFactory.createVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.gui_item.IGuiItemsFactory.createVehicleChassis

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.gui_item.IGuiItemsFactory.createVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.gui_item.IGuiItemsFactory.createVehicleEngine

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.gui_item.IGuiItemsFactory.createVehicleFuelTank

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item.IGuiItemsFactory"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.gui_item.IGuiItemsFactory.createVehicleGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.gui_item.IGuiItemsFactory.createVehicleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.gui_item.IGuiItemsFactory.createVehicleRadio

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.gui_item.IGuiItemsFactory.createVehicleTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.shared.gui_items.gui_item.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.shared.gui_items.gui_item.SoftException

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.gui_items.gui_item.cmp

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.nationSortKeyByIndex

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (index)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item.total_ordering

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.gui_items.gui_item.IGuiItemsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.gui_item.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.shared.gui_items.gui_item.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.shared.gui_items.gui_item.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.shared.gui_items.gui_item.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.shared.gui_items.gui_item.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.shared.gui_items.gui_item.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.shared.gui_items.gui_item.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.shared.gui_items.gui_item.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.shared.gui_items.gui_item.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.shared.gui_items.gui_item.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.shared.gui_items.gui_item.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.shared.gui_items.gui_item.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.shared.gui_items.gui_item.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.shared.gui_items.gui_item.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.shared.gui_items.gui_item.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.shared.gui_items.gui_item.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.shared.gui_items.gui_item.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.shared.gui_items.gui_item.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.shared.gui_items.gui_item.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.shared.gui_items.gui_item.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.shared.gui_items.gui_item.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.shared.gui_items.gui_item.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.shared.gui_items.gui_item.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.shared.gui_items.gui_item.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.shared.gui_items.gui_item.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.shared.gui_items.gui_item.HasIntCD - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.gui_item.HasIntCD - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item.HasIntCD.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.gui_item.HasIntCD - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item.HasIntCD.intCD (Runtime property descriptor)
- gui.shared.gui_items.gui_item.HasIntCD - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item.HasIntCD.nationName (Runtime property descriptor)
- gui.shared.gui_items.gui_item.HasIntCD - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item.HasIntCD._HasIntCD__compare (Runtime class dictionary)
- gui.shared.gui_items.gui_item.HasIntCD - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item.HasIntCD._parseIntCompDescr (Runtime class dictionary)
- gui.shared.gui_items.gui_item.HasIntCD - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item.HasIntCD.nationUserName (Runtime property descriptor)
- gui.shared.gui_items.gui_item - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.shared.gui_items.gui_item - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.shared.gui_items.gui_item.HasStrCD - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.gui_item.HasStrCD - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item.HasStrCD.strCD (Runtime property descriptor)
- gui.shared.gui_items.gui_item - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.gui_item.GUIItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.gui_item.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item.GUIItem.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.gui_item.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item.GUIItem.itemTypeID (Runtime property descriptor)
- gui.shared.gui_items.gui_item.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item.GUIItem.nationName (Runtime property descriptor)
- gui.shared.gui_items.gui_item.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item.GUIItem.strCD (Runtime property descriptor)
- gui.shared.gui_items.gui_item.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item.GUIItem.nationUserName (Runtime property descriptor)
- gui.shared.gui_items.gui_item.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item.GUIItem.intCD (Runtime property descriptor)
- gui.shared.gui_items.gui_item.GUIItem - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item.GUIItem._compare (Runtime class dictionary)
- gui.shared.gui_items.gui_item.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item.GUIItem.intCDO (Runtime property descriptor)
- gui.shared.gui_items.gui_item.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item.GUIItem.nationID (Runtime property descriptor)
- gui.shared.gui_items.gui_item.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item.GUIItem.innationID (Runtime property descriptor)
- gui.shared.gui_items.gui_item - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.gui_item - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.gui_items.gui_item.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)