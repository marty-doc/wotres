# gui.shared.gui_items.vehicle_equipment

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.vehicle_equipment
- **Objects:** 311
- **Updated:** 2026-12-02 11:16:56

## Objects

### gui.shared.gui_items.vehicle_equipment

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/vehicle_equipment.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "DEFAULT_LAYOUT_CAPACITY", 
    "EMPTY_INVENTORY_DATA", 
    "EMPTY_ITEM", 
    "EQUIPMENT_TYPES", 
    "GROUP_ID_BY_FEATURE", 
    "GROUP_ID_BY_LAYOUT", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "IGuiItemsFactory", 
    "ITEM_TYPES", 
    "LAYOUT_ITEM_SIZE", 
    "LayoutIterator", 
    "OptDeviceSlotData", 
    "SETUPS_FEATURES", 
    "SUPPORT_EXT_DATA_FEATURES", 
    "SWITCH_LAYOUT_CAPACITY", 
    "SoftException", 
    "SupplySlot", 
    "TANK_SETUP_GROUPS", 
    "TankSetupLayouts", 
    "VehicleDescriptor", 
    "VehicleEquipment", 
    "ZERO_COMP_DESCR", 
    "_BattleAbilitesEquipment", 
    "_BattleAbilitiesCollector", 
    "_BattleBoostersCollector", 
    "_ConsumablesCollector", 
    "_Equipment", 
    "_EquipmentCollector", 
    "_EquipmentSetupLayout", 
    "_EquipmentsSetupGroups", 
    "_ExpendableCollector", 
    "_ExpendableEquipment", 
    "_OptDevicesCollector", 
    "_OptDevicesEquipment", 
    "_ShellsCollector", 
    "_ShellsEquipment", 
    "_ShellsSetupLayout", 
    "_logger", 
    "absolute_import", 
    "chain", 
    "dependency", 
    "first", 
    "getLayoutCapacity", 
    "listvalues", 
    "logging", 
    "range", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "viewvalues", 
    "weakref"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.DEFAULT_LAYOUT_CAPACITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.EMPTY_ITEM

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.EQUIPMENT_TYPES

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.GUI_ITEM_TYPE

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

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createAccountDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createBadge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createEquipment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createGuiItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createGuiItemFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createGuiItemsOfSameType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBoxID, lootBoxConfig, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createModuleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, itemType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createShell

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createTankman

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createTankmanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, state, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleChassis

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleEngine

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleFuelTank

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleRadio

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.shared.gui_items.vehicle_equipment.ITEM_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.LAYOUT_ITEM_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.LayoutIterator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.LayoutIterator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.LayoutIterator"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

OptDeviceSlotInfo(item, isDynamic)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "isDynamic", 
    "item"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData"
}

### gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new OptDeviceSlotInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData"
}

### gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new OptDeviceSlotInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData"
}

### gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData.isDynamic

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData"
}

### gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData.item

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData"
}

### gui.shared.gui_items.vehicle_equipment.SUPPORT_EXT_DATA_FEATURES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehiclePostProgressionFeatures

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.SWITCH_LAYOUT_CAPACITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.SoftException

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

**Additional Topics:** User Interface, Logging and Diagnostics, Vehicles

### gui.shared.gui_items.vehicle_equipment.SupplySlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_checkSlotCompatibility", 
    "_readMeta", 
    "checkSlotCompatibility", 
    "getSubType", 
    "initSlot", 
    "itemType", 
    "makeCompactDescr", 
    "parseCompactDescr", 
    "readFromSection", 
    "slotID", 
    "tags"
  ], 
  "bases": [
    "items.components.supply_slot_categories.CategoriesHolder"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.SupplySlot._checkSlotCompatibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.SupplySlot"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.SupplySlot._readMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, metaSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.SupplySlot"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.SupplySlot.checkSlotCompatibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.SupplySlot"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.SupplySlot.getSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.SupplySlot"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.SupplySlot.initSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slotSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.SupplySlot"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.SupplySlot.makeCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemTypeID, idxWithinItemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.SupplySlot"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.SupplySlot.parseCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (compDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.SupplySlot"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.SupplySlot.readFromSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.SupplySlot"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.TankSetupLayouts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_BOOSTERS", 
    "EQUIPMENT", 
    "OPTIONAL_DEVICES", 
    "SHELLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 143, 
  "attribute_names": [
    "_VehicleDescriptor__activeGunShotIdx", 
    "_VehicleDescriptor__activeGunShotPosition", 
    "_VehicleDescriptor__activeTurretPos", 
    "_VehicleDescriptor__applyExternalData", 
    "_VehicleDescriptor__boundingRadius", 
    "_VehicleDescriptor__checkCompatibilityWithOptDevices", 
    "_VehicleDescriptor__computeWeight", 
    "_VehicleDescriptor__getChassisEffectNames", 
    "_VehicleDescriptor__getExtDataValue", 
    "_VehicleDescriptor__getIsHullAimingAvailable", 
    "_VehicleDescriptor__get_boundingRadius", 
    "_VehicleDescriptor__initFromCompactDescr", 
    "_VehicleDescriptor__installGun", 
    "_VehicleDescriptor__recoveryOriginalComponents", 
    "_VehicleDescriptor__selectBestHull", 
    "_VehicleDescriptor__selectTurretForGun", 
    "_VehicleDescriptor__setHullAndCall", 
    "_VehicleDescriptor__set_activeGunShotIndex", 
    "_VehicleDescriptor__set_activeGunShotPosition", 
    "_VehicleDescriptor__set_activeTurretPos", 
    "_VehicleDescriptor__updateAttributes", 
    "_customRoleSlotTypeId", 
    "_defaultMaxHealth", 
    "_maxHealth", 
    "_modifications", 
    "_optDevSlotsMap", 
    "_rebuildOptDevSlotsMap", 
    "_updateSupplySlots", 
    "activeGunShotIndex", 
    "activeGunShotPosition", 
    "activeTurretPosition", 
    "applyDescrModifyAttrs", 
    "applyModificationsAttrs", 
    "applyOptDevFactorsForAspect", 
    "applyOptionalDevicesMiscAttrs", 
    "battleModifiers", 
    "boundingRadius", 
    "camouflages", 
    "chassis", 
    "chassisCfg", 
    "clipReloadExtraName", 
    "computeBaseInvisibility", 
    "customRoleSlotTypeId", 
    "defaultMaxHealth", 
    "descrModifyAttrsApplied", 
    "engine", 
    "enhancements", 
    "extras", 
    "extrasDict", 
    "fuelTank", 
    "getComponentsByType", 
    "getCost", 
    "getDevices", 
    "getHitTesterManagers", 
    "getMaxRepairCost", 
    "getModificationsFilter", 
    "getOptDevSupplySlot", 
    "getPostProgressionDynAttrs", 
    "getPostProgressionModifications", 
    "getShot", 
    "getSlotPrefabs", 
    "gun", 
    "gunInstallations", 
    "gunReloadExtraName", 
    "hasAutoSiegeMode", 
    "hasBurnout", 
    "hasBurst", 
    "hasCharge", 
    "hasDualAccuracy", 
    "hasHydraulicChassis", 
    "hasRocketAcceleration", 
    "hasSiegeMode", 
    "hasSpeedometer", 
    "hasStagedJetBoosters", 
    "hasTag", 
    "hasTurboshaftEngine", 
    "hasWheeledDash", 
    "hull", 
    "installComponent", 
    "installCustomRoleSlot", 
    "installEnhancements", 
    "installModifications", 
    "installOptDevsSequence", 
    "installOptionalDevice", 
    "installTurret", 
    "isAutoShootGunVehicle", 
    "isDualgunVehicle", 
    "isHullAimingAvailable", 
    "isPitchHullAimingAvailable", 
    "isTrackWithinTrack", 
    "isTwinGunVehicle", 
    "isUnlimitedClipVehicle", 
    "isWheeledOnMoveRotation", 
    "isWheeledOnSpotRotation", 
    "isWheeledVehicle", 
    "isYawHullAimingAvailable", 
    "iterOptDevsWithSlots", 
    "keepPrereqs", 
    "level", 
    "makeCompactDescr", 
    "maxHealth", 
    "maxHullAimingPitch", 
    "mayInstallComponent", 
    "mayInstallOptDevsSequence", 
    "mayInstallOptionalDevice", 
    "mayInstallTurret", 
    "maySwapOptionalDevice", 
    "mechanicsParams", 
    "minHullAimingPitch", 
    "miscAttrs", 
    "modifications", 
    "name", 
    "objectSlots", 
    "observerPosOnChassis", 
    "observerPosOnTurret", 
    "onSiegeStateChanged", 
    "optionalDevices", 
    "physics", 
    "playerEmblems", 
    "playerInscriptions", 
    "prerequisites", 
    "radio", 
    "rebuildAttrs", 
    "removeOptionalDevice", 
    "role", 
    "rollingFriction", 
    "setCamouflage", 
    "setPlayerEmblem", 
    "setPlayerInscription", 
    "shootExtraName", 
    "shot", 
    "supplySlots", 
    "swapOptionalDevice", 
    "turret", 
    "turrets", 
    "type", 
    "visibilityCheckPoints", 
    "xphysics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__applyExternalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevicesLayouts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__computeWeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Visual Effects, User Interface, Python API and Object Model

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__getExtDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extData, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Localization and Text, Python API and Object Model

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, User Interface, Python API and Object Model

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__get_boundingRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__installGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunID, turretPositionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** User Interface, Vehicles, Entities and Components, Python API and Object Model

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__selectBestHull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, turrets, chassis)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__selectTurretForGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunID, turretPositionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, Turrets and Guns

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__setHullAndCall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hullDescr, callable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Client-Server Communication, User Interface, Python API and Object Model

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunShotPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, turretPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, Turrets and Guns

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__updateAttributes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, XML and Game Configuration, User Interface, Python API and Object Model

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._rebuildOptDevSlotsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._updateSupplySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.activeGunShotIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.activeGunShotPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.activeTurretPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, Turrets and Guns

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.applyDescrModifyAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.applyModificationsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.applyOptDevFactorsForAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, factors, aspect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.applyOptionalDevicesMiscAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.boundingRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.chassisCfg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.clipReloadExtraName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.computeBaseInvisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crewFactor, camouflageId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Detection and Visibility, User Interface, Python API and Object Model

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.customRoleSlotTypeId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.defaultMaxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Damage and Destruction, User Interface, Python API and Object Model

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getComponentsByType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** User Interface, Vehicles, Entities and Components, Python API and Object Model

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemPrices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getHitTesterManagers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getMaxRepairCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getModificationsFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getOptDevSupplySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getPostProgressionDynAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Progression and Economy, Python API and Object Model

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getPostProgressionModifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Progression and Economy, Python API and Object Model

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getShot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getSlotPrefabs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.gunReloadExtraName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, Turrets and Guns

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasAutoSiegeMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, User Interface, Python API and Object Model

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasBurnout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasBurst

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasDualAccuracy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, User Interface, Python API and Object Model

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasHydraulicChassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasRocketAcceleration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasSiegeMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, User Interface, Python API and Object Model

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasSpeedometer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasStagedJetBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasTurboshaftEngine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasWheeledDash

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.installComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** User Interface, Vehicles, Entities and Components, Python API and Object Model

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.installCustomRoleSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.installEnhancements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.installModifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.installOptDevsSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevSequence)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.installOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.installTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, Turrets and Guns

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isAutoShootGunVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isDualgunVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isHullAimingAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, User Interface, Python API and Object Model

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isPitchHullAimingAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, User Interface, Python API and Object Model

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isTwinGunVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isUnlimitedClipVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isWheeledOnMoveRotation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isWheeledOnSpotRotation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isWheeledVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isYawHullAimingAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, User Interface, Python API and Object Model

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.iterOptDevsWithSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.keepPrereqs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.makeCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Damage and Destruction, User Interface, Python API and Object Model

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.maxHullAimingPitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, User Interface, Python API and Object Model

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.mayInstallComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** User Interface, Vehicles, Entities and Components, Python API and Object Model

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.mayInstallOptDevsSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevSequence)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.mayInstallOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.mayInstallTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, Turrets and Guns

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.maySwapOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftID, rightID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.minHullAimingPitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, User Interface, Python API and Object Model

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.modifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.objectSlots

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, siegeMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.prerequisites

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.rebuildAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.removeOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.rollingFriction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, Vehicle Physics and Movement

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.setCamouflage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, camouflageID, startTime, durationDays)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicle Customization, Vehicles, Detection and Visibility, User Interface

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.setPlayerEmblem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, emblemID, startTime, durationDays)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.setPlayerInscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, inscriptionID, startTime, durationDays, color)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Vehicle Customization, User Interface, Python API and Object Model

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.shootExtraName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

**Additional Topics:** Vehicles, User Interface, Localization and Text, Python API and Object Model

### gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.swapOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftID, rightID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleDescriptor"
}

### gui.shared.gui_items.vehicle_equipment.VehicleEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_VehicleEquipment__battleAbilities", 
    "_VehicleEquipment__battleBoosters", 
    "_VehicleEquipment__consumables", 
    "_VehicleEquipment__optDevices", 
    "_VehicleEquipment__setupLayouts", 
    "_VehicleEquipment__shells", 
    "battleAbilities", 
    "battleBoosters", 
    "consumables", 
    "optDevices", 
    "setupLayouts", 
    "shells"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.VehicleEquipment.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleEquipment"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.VehicleEquipment.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleEquipment"
}

### gui.shared.gui_items.vehicle_equipment.VehicleEquipment.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleEquipment"
}

### gui.shared.gui_items.vehicle_equipment.VehicleEquipment.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleEquipment"
}

### gui.shared.gui_items.vehicle_equipment.VehicleEquipment.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleEquipment"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.VehicleEquipment.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.VehicleEquipment"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.ZERO_COMP_DESCR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._BattleAbilitesEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_createItem", 
    "_getItemData", 
    "getIntCDs"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_equipment._ExpendableEquipment"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._BattleAbilitesEquipment._createItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._BattleAbilitesEquipment"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._BattleAbilitesEquipment._getItemData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._BattleAbilitesEquipment"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._BattleAbilitesEquipment.getIntCDs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._BattleAbilitesEquipment"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_equipmentClazz", 
    "_expendableType", 
    "_getSupplySlots", 
    "_guiItemType", 
    "_parse", 
    "setInstalled", 
    "setLayout"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_equipment._ExpendableCollector"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector._equipmentClazz

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector._expendableType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector._getSupplySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector._guiItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector._parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr, capacity, invData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector.setInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector.setLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_expendableType", 
    "_guiItemType", 
    "_invType", 
    "_layoutType"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_equipment._ConsumablesCollector"
  ]
}

### gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector._expendableType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector"
}

### gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector._guiItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector"
}

### gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector._invType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector"
}

### gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector._layoutType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector"
}

### gui.shared.gui_items.vehicle_equipment._ConsumablesCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ConsumablesCollector__getInvData", 
    "_ConsumablesCollector__parseEqs", 
    "_expendableType", 
    "_guiItemType", 
    "_invType", 
    "_layoutType", 
    "_parse"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_equipment._ExpendableCollector"
  ]
}

### gui.shared.gui_items.vehicle_equipment._ConsumablesCollector._ConsumablesCollector__getInvData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ConsumablesCollector"
}

### gui.shared.gui_items.vehicle_equipment._ConsumablesCollector._ConsumablesCollector__parseEqs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (eqsInvData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ConsumablesCollector"
}

### gui.shared.gui_items.vehicle_equipment._ConsumablesCollector._expendableType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ConsumablesCollector"
}

### gui.shared.gui_items.vehicle_equipment._ConsumablesCollector._guiItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ConsumablesCollector"
}

### gui.shared.gui_items.vehicle_equipment._ConsumablesCollector._invType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ConsumablesCollector"
}

### gui.shared.gui_items.vehicle_equipment._ConsumablesCollector._layoutType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ConsumablesCollector"
}

### gui.shared.gui_items.vehicle_equipment._ConsumablesCollector._parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr, capacity, invData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ConsumablesCollector"
}

### gui.shared.gui_items.vehicle_equipment._Equipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_Equipment__capacity", 
    "_Equipment__guiItemType", 
    "_createItem", 
    "_getIntCD", 
    "_getItemData", 
    "_proxy", 
    "_storage", 
    "_validateIndex", 
    "_validateType", 
    "clear", 
    "containsIntCD", 
    "copy", 
    "getCapacity", 
    "getIntCDs", 
    "getItems", 
    "getStorage", 
    "index", 
    "swap"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._Equipment._createItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._Equipment"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._Equipment._getIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._Equipment"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._Equipment._getItemData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._Equipment"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._Equipment._validateIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._Equipment"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.shared.gui_items.vehicle_equipment._Equipment._validateType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._Equipment"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.shared.gui_items.vehicle_equipment._Equipment.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._Equipment"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._Equipment.containsIntCD

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._Equipment"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._Equipment.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._Equipment"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._Equipment.getCapacity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._Equipment"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._Equipment.getIntCDs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._Equipment"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._Equipment.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._Equipment"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._Equipment.getStorage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment._Equipment"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._Equipment.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._Equipment"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._Equipment.swap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftID, rightID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._Equipment"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_EquipmentCollector__setupGroupID", 
    "_EquipmentCollector__setupLayouts", 
    "_EquipmentCollector__slots", 
    "_equipmentClazz", 
    "_equipmentSetupClazz", 
    "_getCapacity", 
    "_getSupplySlots", 
    "_guiItemType", 
    "_installed", 
    "_itemType", 
    "_layout", 
    "_layoutType", 
    "_parse", 
    "_proxy", 
    "_readSlots", 
    "_vehDescr", 
    "installed", 
    "layout", 
    "layoutCapacity", 
    "setByOther", 
    "setInstalled", 
    "setLayout", 
    "setupLayouts", 
    "slots", 
    "swap"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector._EquipmentCollector__setupGroupID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector._equipmentClazz

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector._equipmentSetupClazz

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector._getCapacity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector._getSupplySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector._guiItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector._itemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector._layoutType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector._parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr, capacity, invData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector._readSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, supplySlots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector.installed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector.layout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector.layoutCapacity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector.setByOther

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collector)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector.setInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector.setLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector.slots

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentCollector.swap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftID, rightID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_EquipmentSetupLayout__capacity", 
    "_EquipmentSetupLayout__groupID", 
    "_EquipmentSetupLayout__layoutCapacity", 
    "_EquipmentSetupLayout__layoutIdx", 
    "_EquipmentSetupLayout__setups", 
    "_EquipmentSetupLayout__slotsCapacity", 
    "_getIntCD", 
    "addSetup", 
    "capacity", 
    "containsIntCD", 
    "getIntCDs", 
    "getUniqueItems", 
    "groupID", 
    "hasAlternativeItems", 
    "isInOtherLayout", 
    "isInSetup", 
    "layoutIndex", 
    "setLayoutIndex", 
    "setSetups", 
    "setupByIndex", 
    "setups"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout._EquipmentSetupLayout__layoutCapacity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layoutIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout._getIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.addSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.capacity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.containsIntCD

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.getIntCDs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.getUniqueItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.groupID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.hasAlternativeItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setupIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.isInOtherLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.isInSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.layoutIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.setLayoutIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.setSetups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.setupByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.setups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_EquipmentsSetupGroups__capacity", 
    "_groups", 
    "_parse", 
    "getGroupCapacity", 
    "getLayoutIndex", 
    "getNextLayoutIndex", 
    "groups", 
    "setGroups"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups._parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invData, postProgressionFeatures, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups.getGroupCapacity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups.getLayoutIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups.getNextLayoutIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups.groups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups.setGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ExpendableCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_equipmentClazz", 
    "_expendableType", 
    "_itemType", 
    "_readSlots"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ExpendableCollector._equipmentClazz

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ExpendableCollector"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ExpendableCollector._expendableType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ExpendableCollector"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ExpendableCollector._itemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ExpendableCollector"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ExpendableCollector._readSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, supplySlots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ExpendableCollector"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ExpendableEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ExpendableEquipment__itemsFactory", 
    "_createItem", 
    "_getItemData"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_equipment._Equipment"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ExpendableEquipment._createItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ExpendableEquipment"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ExpendableEquipment._getItemData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ExpendableEquipment"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._OptDevicesCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_OptDevicesCollector__getDynSlotTypeIdx", 
    "_dynSlotType", 
    "_dynSlotTypeIdx", 
    "_dynSlotTypeOptions", 
    "_equipmentClazz", 
    "_guiItemType", 
    "_itemType", 
    "_layoutType", 
    "_parse", 
    "dynSlotType", 
    "dynSlotTypeIdx", 
    "dynSlotTypeOptions", 
    "getSlot", 
    "isSlotHasDynamicSpecialization"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
  ]
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesCollector._OptDevicesCollector__getDynSlotTypeIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._OptDevicesCollector"
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesCollector._equipmentClazz

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._OptDevicesCollector"
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesCollector._guiItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._OptDevicesCollector"
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesCollector._itemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._OptDevicesCollector"
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesCollector._layoutType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._OptDevicesCollector"
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesCollector._parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr, capacity, invData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._OptDevicesCollector"
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesCollector.dynSlotType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment._OptDevicesCollector"
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesCollector.dynSlotTypeIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment._OptDevicesCollector"
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesCollector.dynSlotTypeOptions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment._OptDevicesCollector"
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesCollector.getSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._OptDevicesCollector"
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesCollector.isSlotHasDynamicSpecialization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._OptDevicesCollector"
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_OptDevicesEquipment__itemsFactory", 
    "_createItem", 
    "_getItemData"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_equipment._Equipment"
  ]
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesEquipment._createItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._OptDevicesEquipment"
}

### gui.shared.gui_items.vehicle_equipment._OptDevicesEquipment._getItemData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._OptDevicesEquipment"
}

### gui.shared.gui_items.vehicle_equipment._ShellsCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_ShellsCollector__fixSize", 
    "_ShellsCollector__getDefaultShellsLayout", 
    "_ShellsCollector__itemsFactory", 
    "_ShellsCollector__parseInstalled", 
    "_ShellsCollector__parseLayout", 
    "_equipmentClazz", 
    "_equipmentSetupClazz", 
    "_guiItemType", 
    "_itemType", 
    "_layoutType", 
    "_parse", 
    "getShellsCount", 
    "setInstalled", 
    "setLayout"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_equipment._EquipmentCollector"
  ]
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ShellsCollector._ShellsCollector__fixSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (parsed, capacity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsCollector"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ShellsCollector._ShellsCollector__getDefaultShellsLayout

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsCollector"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ShellsCollector._ShellsCollector__parseInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, installed, shellsLayout, vehDescr, capacity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsCollector"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ShellsCollector._ShellsCollector__parseLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellsInvLayout, vehDescr, capacity, layoutIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsCollector"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ShellsCollector._equipmentClazz

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsCollector"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ShellsCollector._equipmentSetupClazz

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsCollector"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ShellsCollector._guiItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsCollector"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ShellsCollector._itemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsCollector"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ShellsCollector._layoutType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsCollector"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ShellsCollector._parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr, capacity, invData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsCollector"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ShellsCollector.getShellsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsCollector"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ShellsCollector.setInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsCollector"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ShellsCollector.setLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsCollector"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ShellsEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ShellsEquipment__itemsFactory", 
    "_createItem", 
    "_getIntCD", 
    "_getItemData"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_equipment._Equipment"
  ]
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ShellsEquipment._createItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsEquipment"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ShellsEquipment._getIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsEquipment"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ShellsEquipment._getItemData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsEquipment"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ShellsSetupLayout__hasAlternativeAmmo", 
    "ammoLoaded", 
    "ammoLoadedInOtherSetups", 
    "getUniqueItems", 
    "hasAlternativeItems", 
    "isAmmoFull", 
    "isAmmoNotFull"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout"
  ]
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout._ShellsSetupLayout__hasAlternativeAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setupIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout.ammoLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout.ammoLoadedInOtherSetups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout.getUniqueItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout.hasAlternativeItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setupIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout.isAmmoFull

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout.isAmmoNotFull

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Vehicles

### gui.shared.gui_items.vehicle_equipment.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.chain"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.chain"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.getLayoutCapacity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (invData, layout, vehDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.range"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.range"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_equipment.range"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.range"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.range"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_equipment.range"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_equipment.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData._replace (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData._make (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData.isDynamic (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData.item (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.OptDeviceSlotData._asdict (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector - **INHERITS** -> gui.shared.gui_items.vehicle_equipment._ExpendableCollector (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector._getSupplySlots (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector._equipmentClazz (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector.setInstalled (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector.setLayout (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector._expendableType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector._guiItemType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._BattleAbilitiesCollector._parse (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment.chain - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.chain.from_iterable (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.chain - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.chain.next (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._OptDevicesCollector - **INHERITS** -> gui.shared.gui_items.vehicle_equipment._EquipmentCollector (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._OptDevicesCollector - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment._OptDevicesCollector.dynSlotTypeOptions (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment._OptDevicesCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._OptDevicesCollector._equipmentClazz (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._OptDevicesCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._OptDevicesCollector.isSlotHasDynamicSpecialization (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._OptDevicesCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._OptDevicesCollector.getSlot (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._OptDevicesCollector - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment._OptDevicesCollector.dynSlotType (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment._OptDevicesCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._OptDevicesCollector._itemType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._OptDevicesCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._OptDevicesCollector._OptDevicesCollector__getDynSlotTypeIdx (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._OptDevicesCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._OptDevicesCollector._layoutType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._OptDevicesCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._OptDevicesCollector._guiItemType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._OptDevicesCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._OptDevicesCollector._parse (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._OptDevicesCollector - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment._OptDevicesCollector.dynSlotTypeIdx (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentCollector._readSlots (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentCollector._getSupplySlots (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentCollector._equipmentClazz (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentCollector.setLayout (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentCollector._equipmentSetupClazz (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment._EquipmentCollector.installed (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentCollector.setByOther (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentCollector._guiItemType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment._EquipmentCollector.slots (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentCollector._layoutType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment._EquipmentCollector.layoutCapacity (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment._EquipmentCollector.layout (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment._EquipmentCollector.setupLayouts (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentCollector.setInstalled (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentCollector._EquipmentCollector__setupGroupID (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentCollector._itemType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentCollector._getCapacity (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentCollector._parse (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentCollector.swap (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleEquipment - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment.VehicleEquipment - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleEquipment.shells (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleEquipment - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleEquipment.setupLayouts (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleEquipment - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleEquipment.consumables (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleEquipment - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleEquipment.optDevices (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleEquipment - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleEquipment.battleAbilities (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleEquipment - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleEquipment.battleBoosters (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups.getGroupCapacity (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups.getLayoutIndex (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups.getNextLayoutIndex (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups.groups (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups.setGroups (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentsSetupGroups._parse (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.installTurret (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.setCamouflage (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.mayInstallTurret (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.iterOptDevsWithSlots (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.computeBaseInvisibility (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.mayInstallOptionalDevice (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasSpeedometer (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.rollingFriction (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.defaultMaxHealth (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasBurst (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getShot (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasRocketAcceleration (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.gunReloadExtraName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.maxHealth (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getSlotPrefabs (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.swapOptionalDevice (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.setPlayerInscription (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasSiegeMode (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isYawHullAimingAvailable (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.onSiegeStateChanged (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.activeGunShotPosition (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.applyOptDevFactorsForAspect (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.mayInstallComponent (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isWheeledOnMoveRotation (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.shootExtraName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__computeWeight (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getPostProgressionModifications (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.installComponent (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasDualAccuracy (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.applyDescrModifyAttrs (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.modifications (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.objectSlots (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__selectTurretForGun (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.activeTurretPosition (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getCost (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getHitTesterManagers (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getModificationsFilter (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__updateAttributes (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.installModifications (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasHydraulicChassis (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.installOptionalDevice (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__selectBestHull (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isDualgunVehicle (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isAutoShootGunVehicle (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__getExtDataValue (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isTwinGunVehicle (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getPostProgressionDynAttrs (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isUnlimitedClipVehicle (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getOptDevSupplySlot (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getComponentsByType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__installGun (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isWheeledVehicle (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.customRoleSlotTypeId (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isPitchHullAimingAvailable (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.mayInstallOptDevsSequence (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.maxHullAimingPitch (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasBurnout (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.installCustomRoleSlot (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isTrackWithinTrack (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getMaxRepairCost (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.boundingRadius (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._rebuildOptDevSlotsMap (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__setHullAndCall (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.role (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.installOptDevsSequence (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.rebuildAttrs (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.activeGunShotIndex (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.setPlayerEmblem (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__applyExternalData (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasAutoSiegeMode (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isWheeledOnSpotRotation (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasTurboshaftEngine (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.isHullAimingAvailable (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.maySwapOptionalDevice (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.keepPrereqs (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.installEnhancements (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.clipReloadExtraName (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasTag (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.prerequisites (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.chassisCfg (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.applyModificationsAttrs (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._updateSupplySlots (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.getDevices (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.minHullAimingPitch (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasWheeledDash (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.removeOptionalDevice (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.makeCompactDescr (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor._VehicleDescriptor__get_boundingRadius (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasStagedJetBoosters (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.applyOptionalDevicesMiscAttrs (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.VehicleDescriptor - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.VehicleDescriptor.hasCharge (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.SupplySlot - **INHERITS** -> items.components.supply_slot_categories.CategoriesHolder (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment.SupplySlot - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.SupplySlot.initSlot (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.SupplySlot - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.SupplySlot.getSubType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.SupplySlot - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.SupplySlot.makeCompactDescr (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.SupplySlot - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.SupplySlot._checkSlotCompatibility (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.SupplySlot - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.SupplySlot.readFromSection (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.SupplySlot - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.SupplySlot._readMeta (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.SupplySlot - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.SupplySlot.checkSlotCompatibility (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.SupplySlot - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.SupplySlot.parseCompactDescr (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ExpendableCollector - **INHERITS** -> gui.shared.gui_items.vehicle_equipment._EquipmentCollector (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._ExpendableCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ExpendableCollector._readSlots (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ExpendableCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ExpendableCollector._expendableType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ExpendableCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ExpendableCollector._itemType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ExpendableCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ExpendableCollector._equipmentClazz (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.LayoutIterator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment.LayoutIterator - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.LayoutIterator.next (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_equipment._OptDevicesEquipment - **INHERITS** -> gui.shared.gui_items.vehicle_equipment._Equipment (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._OptDevicesEquipment - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._OptDevicesEquipment._createItem (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._OptDevicesEquipment - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._OptDevicesEquipment._getItemData (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector - **INHERITS** -> gui.shared.gui_items.vehicle_equipment._ConsumablesCollector (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector._expendableType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector._invType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector._guiItemType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._BattleBoostersCollector._layoutType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment - **EXPOSES_RUNTIME_INSTANCE** -> items.EQUIPMENT_TYPES (Instance found in module global namespace)
- gui.shared.gui_items.vehicle_equipment._Equipment - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._Equipment.getItems (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._Equipment.containsIntCD (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._Equipment.getIntCDs (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._Equipment._getIntCD (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._Equipment.copy (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._Equipment._getItemData (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._Equipment._validateIndex (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._Equipment.index (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._Equipment._validateType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._Equipment._createItem (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._Equipment.clear (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._Equipment.getCapacity (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._Equipment - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._Equipment.swap (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._Equipment - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment._Equipment.getStorage (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_equipment._BattleAbilitesEquipment - **INHERITS** -> gui.shared.gui_items.vehicle_equipment._ExpendableEquipment (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._BattleAbilitesEquipment - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._BattleAbilitesEquipment.getIntCDs (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._BattleAbilitesEquipment - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._BattleAbilitesEquipment._createItem (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._BattleAbilitesEquipment - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._BattleAbilitesEquipment._getItemData (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ConsumablesCollector - **INHERITS** -> gui.shared.gui_items.vehicle_equipment._ExpendableCollector (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._ConsumablesCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ConsumablesCollector._invType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ConsumablesCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ConsumablesCollector._ConsumablesCollector__getInvData (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ConsumablesCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ConsumablesCollector._expendableType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ConsumablesCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ConsumablesCollector._ConsumablesCollector__parseEqs (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ConsumablesCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ConsumablesCollector._guiItemType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ConsumablesCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ConsumablesCollector._parse (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ConsumablesCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ConsumablesCollector._layoutType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.hasAlternativeItems (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.containsIntCD (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.setLayoutIndex (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.getIntCDs (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout._getIntCD (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.setSetups (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.getUniqueItems (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.capacity (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout._EquipmentSetupLayout__layoutCapacity (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.setupByIndex (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.layoutIndex (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.setups (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.addSetup (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout.groupID (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.vehicle_equipment.TankSetupLayouts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._ShellsEquipment - **INHERITS** -> gui.shared.gui_items.vehicle_equipment._Equipment (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._ShellsEquipment - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ShellsEquipment._createItem (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsEquipment - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ShellsEquipment._getIntCD (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsEquipment - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ShellsEquipment._getItemData (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_equipment.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_equipment._ShellsCollector - **INHERITS** -> gui.shared.gui_items.vehicle_equipment._EquipmentCollector (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._ShellsCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ShellsCollector._ShellsCollector__parseInstalled (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ShellsCollector._equipmentClazz (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ShellsCollector.setLayout (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ShellsCollector._equipmentSetupClazz (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ShellsCollector._ShellsCollector__parseLayout (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ShellsCollector._guiItemType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ShellsCollector._ShellsCollector__fixSize (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ShellsCollector._layoutType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ShellsCollector.setInstalled (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ShellsCollector._itemType (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ShellsCollector.getShellsCount (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ShellsCollector._ShellsCollector__getDefaultShellsLayout (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsCollector - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ShellsCollector._parse (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_equipment - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- gui.shared.gui_items.vehicle_equipment.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment.range - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.range.count (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.range - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.range.index (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment.range - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.range.stop (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.range - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.range.start (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.range - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_equipment.range.step (Runtime property descriptor)
- gui.shared.gui_items.vehicle_equipment.range - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment.range._newrange__getitem_slice (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout - **INHERITS** -> gui.shared.gui_items.vehicle_equipment._EquipmentSetupLayout (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout.isAmmoNotFull (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout.hasAlternativeItems (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout._ShellsSetupLayout__hasAlternativeAmmo (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout.isAmmoFull (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout.ammoLoadedInOtherSetups (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout.getUniqueItems (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ShellsSetupLayout.ammoLoaded (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ExpendableEquipment - **INHERITS** -> gui.shared.gui_items.vehicle_equipment._Equipment (Runtime class __bases__)
- gui.shared.gui_items.vehicle_equipment._ExpendableEquipment - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ExpendableEquipment._createItem (Runtime class dictionary)
- gui.shared.gui_items.vehicle_equipment._ExpendableEquipment - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_equipment._ExpendableEquipment._getItemData (Runtime class dictionary)