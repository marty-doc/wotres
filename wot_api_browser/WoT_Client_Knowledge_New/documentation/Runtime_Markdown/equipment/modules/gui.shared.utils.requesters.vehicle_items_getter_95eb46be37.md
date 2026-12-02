# gui.shared.utils.requesters.vehicle_items_getter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.utils.requesters.vehicle_items_getter
- **Objects:** 49
- **Updated:** 2026-12-02 11:17:33

## Objects

### gui.shared.utils.requesters.vehicle_items_getter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/requesters/vehicle_items_getter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "DecalType", 
    "EQUIPMENT_TYPES", 
    "GUI_ITEM_TYPE", 
    "ItemsPrices", 
    "SoftException", 
    "_MODULES_GETTERS", 
    "_filterByNationAndEqType", 
    "_getAttachment", 
    "_getBattleAbilities", 
    "_getBattleBoosters", 
    "_getCamouflages", 
    "_getChassis", 
    "_getCrewBooks", 
    "_getCrewSkins", 
    "_getDecals", 
    "_getEmblems", 
    "_getEngines", 
    "_getEquipments", 
    "_getGuns", 
    "_getInscriptions", 
    "_getModifications", 
    "_getOptionalDevices", 
    "_getPaints", 
    "_getPersonalNumber", 
    "_getProjectionDecal", 
    "_getRadios", 
    "_getSequence", 
    "_getShells", 
    "_getStatTrackers", 
    "_getStyles", 
    "_getTurrets", 
    "_getVehicles", 
    "absolute_import", 
    "getItemsIterator", 
    "itervalues", 
    "nations", 
    "params", 
    "tankmen", 
    "vehicles", 
    "viewkeys", 
    "viewvalues"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter.DecalType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "EMBLEM", 
    "INSCRIPTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.utils.requesters.vehicle_items_getter.EQUIPMENT_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "battleAbilities", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "regular", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "battleBoosters", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.EQUIPMENT_TYPES"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter.GUI_ITEM_TYPE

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

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_tuplePrice", 
    "copy", 
    "get", 
    "getCrystalPrice", 
    "getPrice", 
    "getPrices", 
    "getSpecialItemPrices", 
    "hasPriceIn", 
    "intersect", 
    "items", 
    "override", 
    "tryGetPrice", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices._tuplePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (priceInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.getCrystalPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor, currencyCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.getPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.getSpecialItemPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencyCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.hasPriceIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor, currencyCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.intersect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.override

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.tryGetPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter.SoftException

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

**Additional Topics:** Client-Server Communication, User Interface, Logging and Diagnostics, Missions and Objectives

### gui.shared.utils.requesters.vehicle_items_getter._filterByNationAndEqType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter._getAttachment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter._getBattleAbilities

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.vehicle_items_getter._getBattleBoosters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter._getCamouflages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Client-Server Communication, Detection and Visibility, User Interface

### gui.shared.utils.requesters.vehicle_items_getter._getChassis

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter._getCrewBooks

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Missions and Objectives

### gui.shared.utils.requesters.vehicle_items_getter._getCrewSkins

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Missions and Objectives

### gui.shared.utils.requesters.vehicle_items_getter._getDecals

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.utils.requesters.vehicle_items_getter._getEmblems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter._getEngines

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter._getEquipments

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter._getGuns

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter._getInscriptions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.utils.requesters.vehicle_items_getter._getModifications

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter._getOptionalDevices

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter._getPaints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.utils.requesters.vehicle_items_getter._getPersonalNumber

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter._getProjectionDecal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.utils.requesters.vehicle_items_getter._getRadios

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter._getSequence

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter._getShells

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.vehicle_items_getter._getStatTrackers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter._getStyles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, User Interface, Missions and Objectives

### gui.shared.utils.requesters.vehicle_items_getter._getTurrets

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Turrets and Guns

### gui.shared.utils.requesters.vehicle_items_getter._getVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter.getItemsIterator

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter.viewkeys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Client-Server Communication, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.vehicle_items_getter.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Client-Server Communication, Missions and Objectives, Vehicles

## Relationships

- gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices - **DECLARES_METHOD** -> gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices._tuplePrice (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices - **DECLARES_METHOD** -> gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.get (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices - **DECLARES_METHOD** -> gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.update (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices - **DECLARES_METHOD** -> gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.hasPriceIn (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices - **DECLARES_METHOD** -> gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.tryGetPrice (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices - **DECLARES_METHOD** -> gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.copy (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices - **DECLARES_METHOD** -> gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.getPrices (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices - **DECLARES_METHOD** -> gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.items (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices - **DECLARES_METHOD** -> gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.getCrystalPrice (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices - **DECLARES_METHOD** -> gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.getSpecialItemPrices (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices - **DECLARES_METHOD** -> gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.intersect (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices - **DECLARES_METHOD** -> gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.override (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices - **DECLARES_METHOD** -> gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.getPrice (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_items_getter - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- gui.shared.utils.requesters.vehicle_items_getter.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.shared.utils.requesters.vehicle_items_getter.DecalType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.vehicle_items_getter.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.utils.requesters.vehicle_items_getter - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.shared.utils.requesters.vehicle_items_getter - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.shared.utils.requesters.vehicle_items_getter - **EXPOSES_RUNTIME_INSTANCE** -> items.EQUIPMENT_TYPES (Instance found in module global namespace)
- gui.shared.utils.requesters.vehicle_items_getter - **IMPORTS** -> gui.shared.items_parameters.params (Runtime module namespace reference)