# gui.shared.gui_items.vehicle_adjusters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.vehicle_adjusters
- **Objects:** 21
- **Updated:** 2026-12-02 11:16:55

## Objects

### gui.shared.gui_items.vehicle_adjusters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/vehicle_adjusters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "LOG_WARNING", 
    "absolute_import", 
    "adisp_process", 
    "applyTankmanSkillOnVehicle", 
    "changeShell", 
    "cmp_helpers", 
    "dependency", 
    "installBattleBoosterOnVehicle", 
    "installEquipment", 
    "installModulesSet", 
    "installOptionalDevice", 
    "installer_module", 
    "removeOptionalDevice", 
    "swapEquipment", 
    "swapOptionalDevice", 
    "tankmen", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_adjusters.GUI_ITEM_TYPE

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

### gui.shared.gui_items.vehicle_adjusters.IItemsCache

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

### gui.shared.gui_items.vehicle_adjusters.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_adjusters.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_adjusters.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_adjusters.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_adjusters.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_adjusters.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_adjusters.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_adjusters.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_adjusters.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_adjusters.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_adjusters.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.vehicle_adjusters.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_adjusters.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.vehicle_adjusters.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.shared.gui_items.vehicle_adjusters.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics, Vehicles

### gui.shared.gui_items.vehicle_adjusters.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.vehicle_adjusters.applyTankmanSkillOnVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, skillsByRolesIdx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Crew and Skills, User Interface

### gui.shared.gui_items.vehicle_adjusters.changeShell

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, slotIndex)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.vehicle_adjusters.installBattleBoosterOnVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.shared.gui_items.vehicle_adjusters.installEquipment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_adjusters.installModulesSet

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_adjusters.installOptionalDevice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.shared.gui_items.vehicle_adjusters.removeOptionalDevice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, slotIndex)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.shared.gui_items.vehicle_adjusters.swapEquipment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, leftID, rightID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.vehicle_adjusters.swapOptionalDevice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, leftID, rigthID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.shared.gui_items.vehicle_adjusters - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_adjusters - **IMPORTS** -> gui.shared.gui_items.processors.module (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_adjusters.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.vehicle_adjusters - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_adjusters.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.vehicle_adjusters.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_adjusters.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.vehicle_adjusters.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_adjusters.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.vehicle_adjusters.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.vehicle_adjusters.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.vehicle_adjusters.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_adjusters.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.vehicle_adjusters.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_adjusters.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.vehicle_adjusters.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_adjusters.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.vehicle_adjusters.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.vehicle_adjusters.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.gui_items.vehicle_adjusters - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.gui_items.vehicle_adjusters - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers (Runtime module namespace reference)