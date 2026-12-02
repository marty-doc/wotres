# comp7_light.gui.prb_control.storages.comp7_light_storage

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_light.gui.prb_control.storages.comp7_light_storage
- **Objects:** 33
- **Updated:** 2026-12-02 10:58:47

## Objects

### comp7_light.gui.prb_control.storages.comp7_light_storage

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/prb_control/storages/comp7_light_storage.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "Comp7LightStorage", 
    "IComp7LightController", 
    "SessionStorage", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.storages.comp7_light_storage.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### comp7_light.gui.prb_control.storages.comp7_light_storage.Comp7LightStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_Comp7LightStorage__comp7LightController", 
    "_GUI_TYPE", 
    "_determineSelection", 
    "isModeSelected"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.SessionStorage"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.storages.comp7_light_storage.Comp7LightStorage._determineSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.Comp7LightStorage"
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.storages.comp7_light_storage.Comp7LightStorage.isModeSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.Comp7LightStorage"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_GUI_TYPE", 
    "_determineSelection", 
    "_isSelected", 
    "clear", 
    "isModeSelected", 
    "onAvatarBecomePlayer", 
    "release", 
    "suspend"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.LocalStorage"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage._determineSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage"
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage"
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage.isModeSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage"
}

**Additional Topics:** Entities and Components, User Interface

### comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage"
}

**Additional Topics:** User Interface

### comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage"
}

**Additional Topics:** User Interface

## Relationships

- comp7_light.gui.prb_control.storages.comp7_light_storage - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.prb_control.storages.comp7_light_storage.ARENA_GUI_TYPE - **INHERITS** -> constants.ARENA_GUI_TYPE (Runtime class __bases__)
- comp7_light.gui.prb_control.storages.comp7_light_storage.ARENA_GUI_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.prb_control.storages.comp7_light_storage.Comp7LightStorage - **INHERITS** -> gui.prb_control.storages.local_storage.SessionStorage (Runtime class __bases__)
- comp7_light.gui.prb_control.storages.comp7_light_storage.Comp7LightStorage - **DECLARES_METHOD** -> comp7_light.gui.prb_control.storages.comp7_light_storage.Comp7LightStorage.isModeSelected (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.Comp7LightStorage - **DECLARES_METHOD** -> comp7_light.gui.prb_control.storages.comp7_light_storage.Comp7LightStorage._determineSelection (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage - **INHERITS** -> gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)
- comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage - **DECLARES_METHOD** -> comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage.isModeSelected (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage - **DECLARES_METHOD** -> comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage.suspend (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage - **DECLARES_METHOD** -> comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage.clear (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage - **DECLARES_METHOD** -> comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage._determineSelection (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage - **DECLARES_METHOD** -> comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage.onAvatarBecomePlayer (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage - **DECLARES_METHOD** -> comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage.release (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getRoleEquipment (Runtime class dictionary)