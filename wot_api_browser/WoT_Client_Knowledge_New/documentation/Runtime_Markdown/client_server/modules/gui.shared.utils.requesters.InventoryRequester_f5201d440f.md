# gui.shared.utils.requesters.InventoryRequester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.shared.utils.requesters.InventoryRequester
- **Objects:** 153
- **Updated:** 2026-12-02 11:17:26

## Objects

### gui.shared.utils.requesters.InventoryRequester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/requesters/InventoryRequester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "C11N_PROGRESS_LEVEL_IDX", 
    "C11N_PROGRESS_PROGRESS_IDX", 
    "C11N_PROGRESS_VALUE_IDX", 
    "CustomizationInvData", 
    "EXT_DATA_PROGRESSION_KEY", 
    "EXT_DATA_SLOT_KEY", 
    "GUI_ITEM_TYPE", 
    "IInventoryRequester", 
    "InventoryRequester", 
    "LOG_DEBUG", 
    "SkinInvData", 
    "UNBOUND_VEH_KEY", 
    "VEHICLE_NO_INV_ID", 
    "VehicleState", 
    "VehiclesPostProgression", 
    "_DUMMY_VEH_POST_PROGRESSION", 
    "absolute_import", 
    "activeInNationGroup", 
    "defaultdict", 
    "getTypeOfCompactDescr", 
    "iteritems", 
    "iterkeys", 
    "listvalues", 
    "makeIntCompactDescrByID", 
    "map", 
    "namedtuple", 
    "parseIntCompactDescr", 
    "print_function", 
    "tankmen", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "getCacheValue", 
    "getCacheValueByPath"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester._getDefaultDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester.getCacheValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester.getCacheValueByPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.C11N_PROGRESS_LEVEL_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.C11N_PROGRESS_PROGRESS_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.C11N_PROGRESS_VALUE_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.CustomizationInvData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "DRESSED", 
    "ITEMS", 
    "NOVELTY_DATA", 
    "OUTFITS", 
    "OUTFITS_POOL", 
    "PROGRESSION", 
    "SERIAL_NUMBERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.requesters.InventoryRequester.EXT_DATA_PROGRESSION_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehPostProgression

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.InventoryRequester.EXT_DATA_SLOT_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

customRoleSlotTypeId

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "getC11nItemAppliedOnVehicleCount", 
    "getC11nItemAppliedVehicles", 
    "getC11nItemNoveltyData", 
    "getC11nItemsNoveltyCounters", 
    "getC11nProgressionData", 
    "getC11nProgressionDataForItem", 
    "getC11nProgressionDataForVehicle", 
    "getC11nSerialNumber", 
    "getCacheValue", 
    "getDynSlotTypeID", 
    "getFreeSlots", 
    "getInstalledEnhancements", 
    "getInvIDsIterator", 
    "getInventoryEnhancements", 
    "getItemData", 
    "getItems", 
    "getItemsData", 
    "getIventoryVehiclesCDs", 
    "getOutfitData", 
    "getPreviousItem", 
    "getTankmanData", 
    "getVehExtData", 
    "getVehPostProgression", 
    "getVehPostProgressionFeaturesListByCD", 
    "getVehicleData", 
    "initC11nItemsNoveltyData", 
    "invalidateItem", 
    "updateC11nItemNoveltyData", 
    "updateC11nProgressionData", 
    "updateC11nProgressionDataForItem"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nItemAppliedOnVehicleCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nItemAppliedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nItemNoveltyData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nItemsNoveltyCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemIntCD, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nProgressionDataForItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nProgressionDataForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nSerialNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getCacheValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getDynSlotTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getFreeSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclesSlots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getInstalledEnhancements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getInvIDsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getInventoryEnhancements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getItemData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getItemsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getIventoryVehiclesCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getOutfitData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getPreviousItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, invDataIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getTankmanData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getVehExtData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getVehPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getVehPostProgressionFeaturesListByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.initC11nItemsNoveltyData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.invalidateItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, invIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.updateC11nItemNoveltyData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.updateC11nProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.updateC11nProgressionDataForItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.IInventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "CUSTOMIZATION_PROGRESS_DATA", 
    "ITEM_DATA", 
    "OUTFIT_DATA", 
    "TMAN_DATA", 
    "VEH_DATA", 
    "_InventoryRequester__getC11nItemNoveltyDataForVehicle", 
    "_InventoryRequester__getCrewSkinsData", 
    "_InventoryRequester__getCustomizationsData", 
    "_InventoryRequester__getItemsData", 
    "_InventoryRequester__getMaker", 
    "_InventoryRequester__getNewCustomizationsItemsData", 
    "_InventoryRequester__getTankmanData", 
    "_InventoryRequester__getTankmenData", 
    "_InventoryRequester__getVehiclesData", 
    "_InventoryRequester__makeItem", 
    "_InventoryRequester__makeOutfit", 
    "_InventoryRequester__makeSimpleItem", 
    "_InventoryRequester__makeTankman", 
    "_InventoryRequester__makeVehicle", 
    "_InventoryRequester__updateC11nProgressionDataForItem", 
    "_requestCache", 
    "_response", 
    "clear", 
    "getC11nItemAppliedOnVehicleCount", 
    "getC11nItemAppliedVehicles", 
    "getC11nItemNoveltyData", 
    "getC11nItemsNoveltyCounters", 
    "getC11nProgressionData", 
    "getC11nProgressionDataForItem", 
    "getC11nProgressionDataForVehicle", 
    "getC11nSerialNumber", 
    "getDynSlotTypeID", 
    "getFreeSlots", 
    "getInstalledEnhancements", 
    "getInvIDsIterator", 
    "getInventoryEnhancements", 
    "getItemData", 
    "getItems", 
    "getItemsData", 
    "getIventoryVehiclesCDs", 
    "getOutfitData", 
    "getPreviousItem", 
    "getTankmanData", 
    "getVehExtData", 
    "getVehPostProgression", 
    "getVehPostProgressionFeaturesListByCD", 
    "getVehicleData", 
    "initC11nItemsNoveltyData", 
    "invalidateItem", 
    "updateC11nItemNoveltyData", 
    "updateC11nProgressionData", 
    "updateC11nProgressionDataForItem"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IInventoryRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.CUSTOMIZATION_PROGRESS_DATA

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

CUSTOMIZATION_PROGRESS_DATA(currentLevel, currentProgressOnLevel, maxProgressOnLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.ITEM_DATA

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

ITEM_DATA(compDescr, descriptor, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Python API and Object Model

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.OUTFIT_DATA

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

OUTFIT_DATA(compDescr, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.TMAN_DATA

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

TMAN_DATA(compDescr, descriptor, vehicle, invID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Python API and Object Model

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.VEH_DATA

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

VEH_DATA(compDescr, descriptor, invID, crew)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getC11nItemNoveltyDataForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getCrewSkinsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getCustomizationsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getItemsData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getMaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getNewCustomizationsItemsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getTankmanData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanItemsData, invID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getTankmenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getVehiclesData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__makeItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, invDataIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__makeOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__makeSimpleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__makeTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__makeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__updateC11nProgressionDataForItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemIntCD, itemData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nItemAppliedOnVehicleCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nItemAppliedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nItemNoveltyData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nItemsNoveltyCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemIntCD, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nProgressionDataForItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nProgressionDataForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nSerialNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getDynSlotTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getFreeSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclesSlots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getInstalledEnhancements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getInvIDsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getInventoryEnhancements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getItemData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getItemsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getIventoryVehiclesCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getOutfitData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getPreviousItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, invDataIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getTankmanData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getVehExtData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getVehPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getVehPostProgressionFeaturesListByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.initC11nItemsNoveltyData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.invalidateItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, invIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.updateC11nItemNoveltyData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.updateC11nProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.InventoryRequester.InventoryRequester.updateC11nProgressionDataForItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.InventoryRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.InventoryRequester.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.SkinInvData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ITEMS", 
    "OUTFITS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.UNBOUND_VEH_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.VEHICLE_NO_INV_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.VehicleState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_VehicleState__getDefaultDisabledSwitchesState", 
    "_VehicleState__getDefaultFeaturesState", 
    "_VehicleState__getDefaultPairsState", 
    "_VehicleState__getDefaultUnlocksState", 
    "_disabledSwitches", 
    "_features", 
    "_pairs", 
    "_unlocks", 
    "addDisabledSwitch", 
    "addFeature", 
    "addUnlock", 
    "clean", 
    "disabledSwitches", 
    "features", 
    "getDefaultState", 
    "getPair", 
    "hasFeature", 
    "isEmpty", 
    "isResearchedTree", 
    "isSwitchDisabled", 
    "isUnlocked", 
    "pairs", 
    "removeDisabledSwitch", 
    "removeFeature", 
    "removePair", 
    "removeUnlock", 
    "setPair", 
    "toActionCDs", 
    "toBattleActionCDsPack", 
    "toRawData", 
    "toggleSwitchLayout", 
    "unlocks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.VehicleState._VehicleState__getDefaultDisabledSwitchesState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.VehicleState._VehicleState__getDefaultFeaturesState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.VehicleState._VehicleState__getDefaultPairsState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.VehicleState._VehicleState__getDefaultUnlocksState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.VehicleState.addDisabledSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.VehicleState.addFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, featureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.VehicleState.addUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.VehicleState.clean

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.VehicleState.disabledSwitches

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.VehicleState.features

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.VehicleState.getDefaultState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.VehicleState.getPair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.VehicleState.hasFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, featureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.VehicleState.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.VehicleState.isResearchedTree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.InventoryRequester.VehicleState.isSwitchDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.VehicleState.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.VehicleState.pairs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.VehicleState.removeDisabledSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.VehicleState.removeFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, featureID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.VehicleState.removePair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.VehicleState.removeUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.VehicleState.setPair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepID, pairTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.VehicleState.toActionCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.VehicleState.toBattleActionCDsPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.VehicleState.toRawData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.VehicleState.toggleSwitchLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.VehicleState.unlocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehicleState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ROOT_KEY", 
    "_VehiclesPostProgression__data", 
    "_VehiclesPostProgression__dataW", 
    "_storage", 
    "_storageW", 
    "clean", 
    "getDefaultStorage", 
    "getVehicleFeaturesList", 
    "getVehicleState", 
    "removeVehicleState", 
    "setVehicleState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression._storage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression._storageW

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression.clean

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression.getDefaultStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression.getVehicleFeaturesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression.getVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression.removeVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression.setVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCD, vehicleState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.InventoryRequester.activeInNationGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (flag)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.defaultdict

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.defaultdict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.getTypeOfCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.iterkeys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.makeIntCompactDescrByID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypeName, nationID, itemID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.map

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

imap(func, *iterables) --> imap object

Make an iterator that computes the function using arguments from
each of the iterables.  Like map() except that it returns
an iterator instead of a list and that it stops when the shortest
iterable is exhausted instead of filling in None for shorter
iterables.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.map.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.InventoryRequester.map"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.parseIntCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### gui.shared.utils.requesters.InventoryRequester.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

## Relationships

- gui.shared.utils.requesters.InventoryRequester.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.utils.requesters.InventoryRequester.defaultdict - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.defaultdict.copy (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.map - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.InventoryRequester.map - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.map.next (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nItemAppliedOnVehicleCount (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nProgressionData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getVehPostProgression (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getPreviousItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getItems (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getFreeSlots (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.updateC11nProgressionData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getItemData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getOutfitData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.initC11nItemsNoveltyData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nProgressionDataForItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getTankmanData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getInstalledEnhancements (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.invalidateItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nSerialNumber (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getInvIDsIterator (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.updateC11nItemNoveltyData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nProgressionDataForVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getVehPostProgressionFeaturesListByCD (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.updateC11nProgressionDataForItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nItemAppliedVehicles (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getItemsData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getInventoryEnhancements (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nItemNoveltyData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getVehicleData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getIventoryVehiclesCDs (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getDynSlotTypeID (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getC11nItemsNoveltyCounters (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.IInventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.IInventoryRequester.getVehExtData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehicleState.removeDisabledSwitch (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.InventoryRequester.VehicleState.features (Runtime property descriptor)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehicleState._VehicleState__getDefaultDisabledSwitchesState (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehicleState._VehicleState__getDefaultUnlocksState (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehicleState.addFeature (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehicleState._VehicleState__getDefaultPairsState (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehicleState.getDefaultState (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehicleState.isResearchedTree (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehicleState.removePair (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehicleState.addDisabledSwitch (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehicleState.isSwitchDisabled (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehicleState.toActionCDs (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehicleState.removeUnlock (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehicleState.toggleSwitchLayout (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehicleState.isEmpty (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehicleState.hasFeature (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehicleState.setPair (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehicleState.isUnlocked (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehicleState.toRawData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehicleState.addUnlock (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.InventoryRequester.VehicleState.unlocks (Runtime property descriptor)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehicleState.getPair (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.InventoryRequester.VehicleState.disabledSwitches (Runtime property descriptor)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.InventoryRequester.VehicleState.pairs (Runtime property descriptor)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehicleState.removeFeature (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehicleState.toBattleActionCDsPack (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehicleState.clean (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehicleState - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehicleState._VehicleState__getDefaultFeaturesState (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression.setVehicleState (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression.removeVehicleState (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression.getVehicleFeaturesList (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression._storageW (Runtime property descriptor)
- gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression._storage (Runtime property descriptor)
- gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression.clean (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression.getVehicleState (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.VehiclesPostProgression.getDefaultStorage (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.utils.requesters.InventoryRequester - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- gui.shared.utils.requesters.InventoryRequester - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.SkinInvData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.InventoryRequester.CustomizationInvData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IInventoryRequester (Runtime class __bases__)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getPreviousItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__updateC11nProgressionDataForItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__makeSimpleItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.updateC11nProgressionData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getVehPostProgressionFeaturesListByCD (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.TMAN_DATA (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getIventoryVehiclesCDs (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.CUSTOMIZATION_PROGRESS_DATA (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__makeOutfit (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getMaker (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getNewCustomizationsItemsData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nProgressionData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nItemAppliedVehicles (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getTankmanData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getItemsData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester._response (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getTankmanData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__makeItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getC11nItemNoveltyDataForVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getVehExtData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getTankmenData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nItemAppliedOnVehicleCount (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getItemData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getItems (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getVehPostProgression (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nSerialNumber (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.VEH_DATA (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getFreeSlots (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getDynSlotTypeID (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getVehiclesData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__makeVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getOutfitData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.ITEM_DATA (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.initC11nItemsNoveltyData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.OUTFIT_DATA (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nProgressionDataForItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getCustomizationsData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getInstalledEnhancements (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.invalidateItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getInvIDsIterator (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__makeTankman (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nProgressionDataForVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.clear (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.updateC11nProgressionDataForItem (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getItemsData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nItemsNoveltyCounters (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getInventoryEnhancements (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getC11nItemNoveltyData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.getVehicleData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester.updateC11nItemNoveltyData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester.InventoryRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.InventoryRequester.InventoryRequester._InventoryRequester__getCrewSkinsData (Runtime class dictionary)
- gui.shared.utils.requesters.InventoryRequester - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.utils.requesters.InventoryRequester - **IMPORTS** -> BigWorld (Runtime module namespace reference)