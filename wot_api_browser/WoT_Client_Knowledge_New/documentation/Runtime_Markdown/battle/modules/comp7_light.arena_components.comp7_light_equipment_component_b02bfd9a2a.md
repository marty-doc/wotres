# comp7_light.arena_components.comp7_light_equipment_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7_light.arena_components.comp7_light_equipment_component
- **Objects:** 35
- **Updated:** 2026-12-02 10:58:35

## Objects

### comp7_light.arena_components.comp7_light_equipment_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/arena_components/comp7_light_equipment_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "Comp7CoreEquipmentComponent", 
    "Comp7LightEquipmentComponent", 
    "IComp7LightController", 
    "_AoeHealEffect", 
    "_Comp7LightAoeHealEffect", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_AOE_HEAL_EFFECT", 
    "_Comp7CoreEquipmentComponent__clear", 
    "_Comp7CoreEquipmentComponent__onVehicleFeedbackReceived", 
    "_Comp7CoreEquipmentComponent__sessionProvider", 
    "_Comp7CoreEquipmentComponent__updateAoeEffect", 
    "activate", 
    "deactivate"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, vehicleID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Vehicles

### comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__updateAoeEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, vehicleID, value, effectClass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Visual Effects, Entities and Components, User Interface

### comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7_light.arena_components.comp7_light_equipment_component.Comp7LightEquipmentComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_AOE_HEAL_EFFECT"
  ], 
  "bases": [
    "comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7_light.arena_components.comp7_light_equipment_component.Comp7LightEquipmentComponent._AOE_HEAL_EFFECT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.Comp7LightEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Visual Effects, Entities and Components, User Interface

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Modes and Scenarios, User Interface

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### comp7_light.arena_components.comp7_light_equipment_component._AoeHealEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getPath", 
    "_updateRadius"
  ], 
  "bases": [
    "comp7_core.arena_components.comp7_core_equipment_component._Effect"
  ]
}

**Additional Topics:** Equipment and Consumables, Visual Effects, Entities and Components, User Interface

### comp7_light.arena_components.comp7_light_equipment_component._AoeHealEffect._getPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component._AoeHealEffect"
}

**Additional Topics:** Equipment and Consumables, Visual Effects, Entities and Components, File System and Packages

### comp7_light.arena_components.comp7_light_equipment_component._AoeHealEffect._updateRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, root, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component._AoeHealEffect"
}

**Additional Topics:** Equipment and Consumables, Visual Effects, Entities and Components, User Interface

### comp7_light.arena_components.comp7_light_equipment_component._Comp7LightAoeHealEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_Comp7LightAoeHealEffect__comp7LightController", 
    "_modeController"
  ], 
  "bases": [
    "comp7_core.arena_components.comp7_core_equipment_component._AoeHealEffect"
  ]
}

**Additional Topics:** Equipment and Consumables, Visual Effects, Entities and Components, User Interface

### comp7_light.arena_components.comp7_light_equipment_component._Comp7LightAoeHealEffect._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component._Comp7LightAoeHealEffect"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Modes and Scenarios, Visual Effects

## Relationships

- comp7_light.arena_components.comp7_light_equipment_component._AoeHealEffect - **INHERITS** -> comp7_core.arena_components.comp7_core_equipment_component._Effect (Runtime class __bases__)
- comp7_light.arena_components.comp7_light_equipment_component._AoeHealEffect - **DECLARES_METHOD** -> comp7_light.arena_components.comp7_light_equipment_component._AoeHealEffect._getPath (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component._AoeHealEffect - **DECLARES_METHOD** -> comp7_light.arena_components.comp7_light_equipment_component._AoeHealEffect._updateRadius (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.arena_components.comp7_light_equipment_component._Comp7LightAoeHealEffect - **INHERITS** -> comp7_core.arena_components.comp7_core_equipment_component._AoeHealEffect (Runtime class __bases__)
- comp7_light.arena_components.comp7_light_equipment_component._Comp7LightAoeHealEffect - **DECLARES_PROPERTY** -> comp7_light.arena_components.comp7_light_equipment_component._Comp7LightAoeHealEffect._modeController (Runtime property descriptor)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController - **DECLARES_METHOD** -> comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController - **DECLARES_METHOD** -> comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController - **DECLARES_METHOD** -> comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController - **DECLARES_METHOD** -> comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController - **DECLARES_METHOD** -> comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController - **DECLARES_METHOD** -> comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController - **DECLARES_METHOD** -> comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController - **DECLARES_METHOD** -> comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController - **DECLARES_METHOD** -> comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController - **DECLARES_METHOD** -> comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController - **DECLARES_METHOD** -> comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController - **DECLARES_METHOD** -> comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController - **DECLARES_METHOD** -> comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController - **DECLARES_METHOD** -> comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController - **DECLARES_METHOD** -> comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController - **DECLARES_METHOD** -> comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController - **DECLARES_METHOD** -> comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.Comp7LightEquipmentComponent - **INHERITS** -> comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent (Runtime class __bases__)
- comp7_light.arena_components.comp7_light_equipment_component.Comp7LightEquipmentComponent - **DECLARES_METHOD** -> comp7_light.arena_components.comp7_light_equipment_component.Comp7LightEquipmentComponent._AOE_HEAL_EFFECT (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent - **DECLARES_METHOD** -> comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__clear (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent - **DECLARES_METHOD** -> comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent.activate (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent - **DECLARES_METHOD** -> comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent.deactivate (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent - **DECLARES_METHOD** -> comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__onVehicleFeedbackReceived (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent - **DECLARES_METHOD** -> comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__updateAoeEffect (Runtime class dictionary)