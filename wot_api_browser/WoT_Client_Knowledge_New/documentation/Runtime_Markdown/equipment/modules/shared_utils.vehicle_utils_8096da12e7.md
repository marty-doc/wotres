# shared_utils.vehicle_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/shared_utils.vehicle_utils
- **Objects:** 30
- **Updated:** 2026-12-02 11:22:44

## Objects

### shared_utils.vehicle_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/shared_utils/vehicle_utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BigWorld", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "LOG_DEBUG", 
    "ModuleDependencies", 
    "NetworkFilters", 
    "TankPartIndexes", 
    "_MODULES_INSTALL_ORDER", 
    "absolute_import", 
    "adisp_process", 
    "createWheelFilters", 
    "dependency", 
    "g_paramsCache", 
    "getMatinfo", 
    "getPreviewInstallerProcessor", 
    "getTypeOfCompactDescr", 
    "vehicles"
  ]
}

**Additional Topics:** Vehicles

### shared_utils.vehicle_utils.GUI_ITEM_TYPE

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

**Additional Topics:** Vehicles

### shared_utils.vehicle_utils.IItemsCache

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

**Additional Topics:** Vehicles

### shared_utils.vehicle_utils.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "shared_utils.vehicle_utils.IItemsCache"
}

**Additional Topics:** Vehicles

### shared_utils.vehicle_utils.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.vehicle_utils.IItemsCache"
}

**Additional Topics:** Vehicles

### shared_utils.vehicle_utils.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.vehicle_utils.IItemsCache"
}

**Additional Topics:** Vehicles

### shared_utils.vehicle_utils.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "shared_utils.vehicle_utils.IItemsCache"
}

**Additional Topics:** Vehicles

### shared_utils.vehicle_utils.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.vehicle_utils.IItemsCache"
}

**Additional Topics:** Vehicles

### shared_utils.vehicle_utils.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.vehicle_utils.IItemsCache"
}

**Additional Topics:** Vehicles

### shared_utils.vehicle_utils.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "shared_utils.vehicle_utils.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Vehicles

### shared_utils.vehicle_utils.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### shared_utils.vehicle_utils.ModuleDependencies

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ModuleDependencies__addConflicted", 
    "_ModuleDependencies__conflictedModulesCD", 
    "_ModuleDependencies__getSuitableModulesForGun", 
    "_ModuleDependencies__hasConflicted", 
    "_ModuleDependencies__initConflictedList", 
    "_ModuleDependencies__stockModules", 
    "_getModule", 
    "_installModule", 
    "clearConflictedModules", 
    "dispose", 
    "getConflictedModules", 
    "getSuitableChassis", 
    "hasConflicted", 
    "updateConflicted"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### shared_utils.vehicle_utils.ModuleDependencies._ModuleDependencies__addConflicted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, moduleTypeID, moduleCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.vehicle_utils.ModuleDependencies"
}

**Additional Topics:** Vehicles

### shared_utils.vehicle_utils.ModuleDependencies._ModuleDependencies__getSuitableModulesForGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIntCD, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.vehicle_utils.ModuleDependencies"
}

**Additional Topics:** Vehicles

### shared_utils.vehicle_utils.ModuleDependencies._ModuleDependencies__initConflictedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.vehicle_utils.ModuleDependencies"
}

**Additional Topics:** Vehicles

### shared_utils.vehicle_utils.ModuleDependencies._getModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.vehicle_utils.ModuleDependencies"
}

**Additional Topics:** Vehicles

### shared_utils.vehicle_utils.ModuleDependencies._installModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.vehicle_utils.ModuleDependencies"
}

**Additional Topics:** Vehicles

### shared_utils.vehicle_utils.ModuleDependencies.clearConflictedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.vehicle_utils.ModuleDependencies"
}

**Additional Topics:** Vehicles

### shared_utils.vehicle_utils.ModuleDependencies.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.vehicle_utils.ModuleDependencies"
}

**Additional Topics:** Vehicles

### shared_utils.vehicle_utils.ModuleDependencies.getConflictedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.vehicle_utils.ModuleDependencies"
}

**Additional Topics:** Vehicles

### shared_utils.vehicle_utils.ModuleDependencies.getSuitableChassis

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.vehicle_utils.ModuleDependencies"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### shared_utils.vehicle_utils.ModuleDependencies.hasConflicted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.vehicle_utils.ModuleDependencies"
}

**Additional Topics:** Vehicles

### shared_utils.vehicle_utils.ModuleDependencies.updateConflicted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, moduleId, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.vehicle_utils.ModuleDependencies"
}

**Additional Topics:** Vehicles

### shared_utils.vehicle_utils.TankPartIndexes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### shared_utils.vehicle_utils.TankPartIndexes.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.vehicle_utils.TankPartIndexes"
}

**Additional Topics:** Vehicles

### shared_utils.vehicle_utils.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Vehicles

### shared_utils.vehicle_utils.createWheelFilters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### shared_utils.vehicle_utils.getMatinfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleEntity, partIndex, matKind, isWheeledVehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### shared_utils.vehicle_utils.getPreviewInstallerProcessor

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### shared_utils.vehicle_utils.getTypeOfCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

## Relationships

- shared_utils.vehicle_utils.ModuleDependencies - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- shared_utils.vehicle_utils.ModuleDependencies - **DECLARES_METHOD** -> shared_utils.vehicle_utils.ModuleDependencies._ModuleDependencies__initConflictedList (Runtime class dictionary)
- shared_utils.vehicle_utils.ModuleDependencies - **DECLARES_METHOD** -> shared_utils.vehicle_utils.ModuleDependencies._getModule (Runtime class dictionary)
- shared_utils.vehicle_utils.ModuleDependencies - **DECLARES_METHOD** -> shared_utils.vehicle_utils.ModuleDependencies.hasConflicted (Runtime class dictionary)
- shared_utils.vehicle_utils.ModuleDependencies - **DECLARES_METHOD** -> shared_utils.vehicle_utils.ModuleDependencies.getSuitableChassis (Runtime class dictionary)
- shared_utils.vehicle_utils.ModuleDependencies - **DECLARES_METHOD** -> shared_utils.vehicle_utils.ModuleDependencies._ModuleDependencies__getSuitableModulesForGun (Runtime class dictionary)
- shared_utils.vehicle_utils.ModuleDependencies - **DECLARES_METHOD** -> shared_utils.vehicle_utils.ModuleDependencies.dispose (Runtime class dictionary)
- shared_utils.vehicle_utils.ModuleDependencies - **DECLARES_METHOD** -> shared_utils.vehicle_utils.ModuleDependencies._ModuleDependencies__addConflicted (Runtime class dictionary)
- shared_utils.vehicle_utils.ModuleDependencies - **DECLARES_METHOD** -> shared_utils.vehicle_utils.ModuleDependencies._installModule (Runtime class dictionary)
- shared_utils.vehicle_utils.ModuleDependencies - **DECLARES_METHOD** -> shared_utils.vehicle_utils.ModuleDependencies.updateConflicted (Runtime class dictionary)
- shared_utils.vehicle_utils.ModuleDependencies - **DECLARES_METHOD** -> shared_utils.vehicle_utils.ModuleDependencies.clearConflictedModules (Runtime class dictionary)
- shared_utils.vehicle_utils.ModuleDependencies - **DECLARES_METHOD** -> shared_utils.vehicle_utils.ModuleDependencies.getConflictedModules (Runtime class dictionary)
- shared_utils.vehicle_utils.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- shared_utils.vehicle_utils - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- shared_utils.vehicle_utils - **IMPORTS** -> NetworkFilters (Runtime module namespace reference)
- shared_utils.vehicle_utils - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- shared_utils.vehicle_utils.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- shared_utils.vehicle_utils.IItemsCache - **DECLARES_PROPERTY** -> shared_utils.vehicle_utils.IItemsCache.waitForSync (Runtime property descriptor)
- shared_utils.vehicle_utils.IItemsCache - **DECLARES_PROPERTY** -> shared_utils.vehicle_utils.IItemsCache.items (Runtime property descriptor)
- shared_utils.vehicle_utils.IItemsCache - **DECLARES_PROPERTY** -> shared_utils.vehicle_utils.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- shared_utils.vehicle_utils.IItemsCache - **DECLARES_METHOD** -> shared_utils.vehicle_utils.IItemsCache.update (Runtime class dictionary)
- shared_utils.vehicle_utils.IItemsCache - **DECLARES_METHOD** -> shared_utils.vehicle_utils.IItemsCache.fini (Runtime class dictionary)
- shared_utils.vehicle_utils.IItemsCache - **DECLARES_METHOD** -> shared_utils.vehicle_utils.IItemsCache.init (Runtime class dictionary)
- shared_utils.vehicle_utils.IItemsCache - **DECLARES_METHOD** -> shared_utils.vehicle_utils.IItemsCache.onDisconnected (Runtime class dictionary)
- shared_utils.vehicle_utils.TankPartIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- shared_utils.vehicle_utils.TankPartIndexes - **DECLARES_METHOD** -> shared_utils.vehicle_utils.TankPartIndexes.getName (Runtime class dictionary)
- shared_utils.vehicle_utils - **IMPORTS** -> BigWorld (Runtime module namespace reference)