# comp7_light.gui.prb_control.entities.pre_queue.permissions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_light.gui.prb_control.entities.pre_queue.permissions
- **Objects:** 27
- **Updated:** 2026-12-02 10:58:46

## Objects

### comp7_light.gui.prb_control.entities.pre_queue.permissions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/prb_control/entities/pre_queue/permissions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "Comp7LightPermissions", 
    "IComp7LightController", 
    "PreQueuePermissions", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### comp7_light.gui.prb_control.entities.pre_queue.permissions.Comp7LightPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_Comp7LightPermissions__comp7LightController", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### comp7_light.gui.prb_control.entities.pre_queue.permissions.Comp7LightPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.Comp7LightPermissions"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController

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

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### comp7_light.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "canChangeVehicle", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.permissions.IPrbPermissions"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### comp7_light.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### comp7_light.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

## Relationships

- comp7_light.gui.prb_control.entities.pre_queue.permissions - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.Comp7LightPermissions - **INHERITS** -> gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.Comp7LightPermissions - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.permissions.Comp7LightPermissions.canCreateSquad (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions - **INHERITS** -> gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canChangeVehicle (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canCreateSquad (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.getRoleEquipment (Runtime class dictionary)