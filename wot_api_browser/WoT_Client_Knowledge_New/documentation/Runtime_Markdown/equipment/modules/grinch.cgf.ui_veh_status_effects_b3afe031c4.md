# grinch.cgf.ui_veh_status_effects

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch.cgf.ui_veh_status_effects
- **Objects:** 246
- **Updated:** 2026-12-02 11:00:13

## Objects

### grinch.cgf.ui_veh_status_effects

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/cgf/ui_veh_status_effects.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "DART_EXPIRABLE", 
    "ExpirableBase", 
    "ExpirableChasedByMissile", 
    "ExpirableGrinchFrost", 
    "ExpirableGrinchGlue", 
    "ExpirableGrinchSonarMarked", 
    "ExpirableGrinchSonarRevealed", 
    "ExpirableHealingInterrupted", 
    "FREEZER_EXPIRABLE", 
    "GRINCH_STATE_TO_VIEW_STATE_ID", 
    "GameObject", 
    "GrinchDynComponentTrackerSystem", 
    "GrinchHudChasedByMissileVehicleStatusEffectSystem", 
    "GrinchHudGrinchHealingInterruptedStatusEffectSystem", 
    "GrinchVehicleStatusEffectSystem", 
    "IBattleSessionProvider", 
    "IS_CLIENT", 
    "IS_EDITOR", 
    "SONAR_EXPIRABLE", 
    "TYPE_CHECKING", 
    "Vehicle", 
    "_logger", 
    "_setupExpirableCmp", 
    "absolute_import", 
    "battle_constants", 
    "dependency", 
    "getVehicleFromGO", 
    "grinch_battle_constants", 
    "logging", 
    "sound_helpers"
  ]
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.DART_EXPIRABLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

grinch_dart_expirable

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.ExpirableBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "dynComponentName", 
    "endTime", 
    "hasBeenChanged", 
    "startTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.ExpirableBase.dynComponentName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.ExpirableBase"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface

### grinch.cgf.ui_veh_status_effects.ExpirableBase.endTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.ExpirableBase"
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.ExpirableBase.hasBeenChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.ExpirableBase"
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.ExpirableBase.startTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.ExpirableBase"
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.ExpirableChasedByMissile

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "dynComponentName", 
    "editorTitle", 
    "endTime", 
    "hasBeenChanged", 
    "startTime"
  ], 
  "bases": [
    "grinch.cgf.components.ExpirableBase"
  ]
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.ExpirableGrinchFrost

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "dynComponentName", 
    "editorTitle", 
    "endTime", 
    "hasBeenChanged", 
    "startTime"
  ], 
  "bases": [
    "grinch.cgf.components.ExpirableBase"
  ]
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.ExpirableGrinchGlue

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "dynComponentName", 
    "editorTitle", 
    "endTime", 
    "hasBeenChanged", 
    "startTime"
  ], 
  "bases": [
    "grinch.cgf.components.ExpirableBase"
  ]
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.ExpirableGrinchSonarMarked

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "dynComponentName", 
    "editorTitle", 
    "endTime", 
    "hasBeenChanged", 
    "startTime"
  ], 
  "bases": [
    "grinch.cgf.components.ExpirableBase"
  ]
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.ExpirableGrinchSonarRevealed

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "dynComponentName", 
    "editorTitle", 
    "endTime", 
    "hasBeenChanged", 
    "startTime"
  ], 
  "bases": [
    "grinch.cgf.components.ExpirableBase"
  ]
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.ExpirableHealingInterrupted

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "category", 
    "currentEndTime", 
    "domain", 
    "dynComponentName", 
    "editorTitle", 
    "endTime", 
    "hasBeenChanged", 
    "startTime"
  ], 
  "bases": [
    "grinch.cgf.components.ExpirableBase"
  ]
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.FREEZER_EXPIRABLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

freezer_expirable

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.GameObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "INVALID_GAME_OBJECT", 
    "activate", 
    "assignComponent", 
    "componentNames", 
    "deactivate", 
    "destroy", 
    "findRead", 
    "findWrite", 
    "hasComponent", 
    "id", 
    "index", 
    "isActive", 
    "isStatic", 
    "name", 
    "removeComponent", 
    "spaceID", 
    "uuid", 
    "valid", 
    "version"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.GameObject.INVALID_GAME_OBJECT

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.GameObject.activate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

activate(self: CGF.GameObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.GameObject.assignComponent

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

assignComponent(self: CGF.GameObject, arg0: BW::ScriptObject) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface

### grinch.cgf.ui_veh_status_effects.GameObject.componentNames

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

componentNames(self: CGF.GameObject) -> BW::ScriptList

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface

### grinch.cgf.ui_veh_status_effects.GameObject.deactivate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

deactivate(self: CGF.GameObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.GameObject.destroy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

destroy(self: CGF.GameObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

**Additional Topics:** Damage and Destruction, Visual Effects

### grinch.cgf.ui_veh_status_effects.GameObject.findRead

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

findRead(self: CGF.GameObject, arg0: BW::ScriptObject) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.GameObject.findWrite

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

findWrite(self: CGF.GameObject, arg0: BW::ScriptObject) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.GameObject.hasComponent

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

hasComponent(self: CGF.GameObject, arg0: BW::ScriptObject) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface

### grinch.cgf.ui_veh_status_effects.GameObject.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.GameObject.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.GameObject.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.GameObject.isStatic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.GameObject.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.GameObject.removeComponent

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removeComponent(self: CGF.GameObject, arg0: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface

### grinch.cgf.ui_veh_status_effects.GameObject.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

**Additional Topics:** BigWorld Engine, Visual Effects

### grinch.cgf.ui_veh_status_effects.GameObject.uuid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.GameObject.valid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.GameObject.version

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.GrinchDynComponentTrackerSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "FrostCreated", 
    "FrostIterate", 
    "GlueCreated", 
    "GlueIterate", 
    "HealingInterruptedCreated", 
    "HealingInterruptedIterate", 
    "Reactions", 
    "RevealCreated", 
    "RevealIterate", 
    "SonarCreated", 
    "SonarIterate", 
    "_onUpdate", 
    "commonUpdate", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.ui_veh_status_effects.GrinchDynComponentTrackerSystem._onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchDynComponentTrackerSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.ui_veh_status_effects.GrinchDynComponentTrackerSystem.commonUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchDynComponentTrackerSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.ui_veh_status_effects.GrinchDynComponentTrackerSystem.periodUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchDynComponentTrackerSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "Activated", 
    "Reactions", 
    "Removed", 
    "Reset", 
    "_GRINCH_INCOMING_GUIDED_MISSILE_SOUND", 
    "_VIEW_STATE_ID", 
    "_guiSessionProvider", 
    "_hideStatusEffect", 
    "_isPlayerVehicle", 
    "_onMissileActivated", 
    "_onMissileRemoved", 
    "_onVehicleKilled", 
    "_resetIncomingMissiles", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem._hideStatusEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem._isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle, playerAvatar)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem._onMissileActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirableGO, playerAvatar)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem._onMissileRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirableGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem._onVehicleKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, victimID, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem._resetIncomingMissiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.ui_veh_status_effects.GrinchHudGrinchHealingInterruptedStatusEffectSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "Activated", 
    "Iterate", 
    "Reactions", 
    "Removed", 
    "_VIEW_STATE_ID", 
    "_guiSessionProvider", 
    "_updateHealingInterrupt", 
    "commonUpdate", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Visual Effects, Platform and System Integration

### grinch.cgf.ui_veh_status_effects.GrinchHudGrinchHealingInterruptedStatusEffectSystem._updateHealingInterrupt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchHudGrinchHealingInterruptedStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration

### grinch.cgf.ui_veh_status_effects.GrinchHudGrinchHealingInterruptedStatusEffectSystem.commonUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchHudGrinchHealingInterruptedStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration

### grinch.cgf.ui_veh_status_effects.GrinchHudGrinchHealingInterruptedStatusEffectSystem.periodUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchHudGrinchHealingInterruptedStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration

### grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CreatedFrost", 
    "CreatedGlue", 
    "CreatedSonar", 
    "IterateFrost", 
    "IterateGlue", 
    "IterateSonar", 
    "Reactions", 
    "RemovedFrost", 
    "RemovedGlue", 
    "RemovedSonar", 
    "_checkAndShowStatusEffect", 
    "_onRemoveComponent", 
    "_setupAndShowStatusEffect", 
    "_showStatusEffect", 
    "commonUpdate", 
    "guiSessionProvider", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem._checkAndShowStatusEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirable, playerAvatar)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem._onRemoveComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirable, playerAvatar)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem._setupAndShowStatusEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleGO, expirable, playerAvatar)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem._showStatusEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirable, status, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem.commonUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem.periodUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Visual Effects

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Visual Effects

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Visual Effects, Entities and Components

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Social Features and Communication

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Controls and Input, Social Features and Communication

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Security and Validation, Vehicles

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Replays and Battle Recording

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Visual Effects, Entities and Components

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Visual Effects, Entities and Components

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Visual Effects, Entities and Components

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Visual Effects, Missions and Objectives

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Visual Effects

### grinch.cgf.ui_veh_status_effects.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.SONAR_EXPIRABLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sonar_expirable

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 154, 
  "attribute_names": [
    "_Vehicle__appearanceCache", 
    "_Vehicle__checkDelayedRespawn", 
    "_Vehicle__getCollisionComponent", 
    "_Vehicle__getDynamicImpulse", 
    "_Vehicle__getImpulse", 
    "_Vehicle__initAdditionalFilters", 
    "_Vehicle__logVehicle", 
    "_Vehicle__onActivateAppearance", 
    "_Vehicle__onAppearanceReady", 
    "_Vehicle__onCreateAppearanceComponents", 
    "_Vehicle__onVehicleDeath", 
    "_Vehicle__onVehicleInfoAdded", 
    "_Vehicle__resetAppearance", 
    "_Vehicle__setDamageStickers", 
    "_Vehicle__settingsCore", 
    "_Vehicle__showDynamicCollisionEffect", 
    "_Vehicle__showStaticCollisionEffect", 
    "_Vehicle__specialSounds", 
    "_Vehicle__startWGPhysics", 
    "_Vehicle__stopExtras", 
    "_Vehicle__stopWGPhysics", 
    "_Vehicle__updateCachedStunInfo", 
    "_Vehicle__updateModifiers", 
    "_isDestructibleMayBeBroken", 
    "activeGunIndexes", 
    "addCameraCollider", 
    "addModel", 
    "battleModifiers", 
    "calcMaxComponentIdx", 
    "cameraTargetMatrix", 
    "changeVehicleExtrasSetting", 
    "collideSegmentExt", 
    "confirmTurretDetachment", 
    "deferredRespawnVehicle", 
    "delModel", 
    "drawEdge", 
    "dualGunIndex", 
    "events", 
    "getAimParams", 
    "getBounds", 
    "getDescr", 
    "getExtraHitPoint", 
    "getGunBurstParams", 
    "getMasterVehID", 
    "getMatinfo", 
    "getOptionalDevices", 
    "getServerGunAngles", 
    "getSiegeSwitchTimeLeft", 
    "getSpeed", 
    "getStunInfo", 
    "getVehicleMechanicComponent", 
    "getVseContextInstance", 
    "guiSessionProvider", 
    "hasMovingFlags", 
    "hasSpeedometer", 
    "isAlive", 
    "isEnteringWorld", 
    "isMainMultiGun", 
    "isOnFire", 
    "isPitchHullAimingAvailable", 
    "isPlayerTeam", 
    "isPostmortemViewPointDefined", 
    "isScout", 
    "isTrackWithinTrack", 
    "isTurretDetached", 
    "isTurretDetachmentConfirmationNeeded", 
    "isTurretMarkedForDetachment", 
    "isWheeledTech", 
    "label", 
    "lobbyContext", 
    "maxHealth", 
    "notifyInputKeysDown", 
    "onActiveDualGunChanged", 
    "onArenaDestroyed", 
    "onDebuffEffectApplied", 
    "onDestroy", 
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed", 
    "onEnterWorld", 
    "onExtraHitted", 
    "onHealthChanged", 
    "onLeaveWorld", 
    "onPushed", 
    "onSiegeStateUpdated", 
    "onStaticCollision", 
    "onVehiclePickup", 
    "quickShellChangerIsActive", 
    "refreshNationalVoice", 
    "reload", 
    "removeCameraCollider", 
    "removeEdge", 
    "resetProperties", 
    "respawnVehicle", 
    "set_burnoutLevel", 
    "set_crewCompactDescrs", 
    "set_customRoleSlotTypeId", 
    "set_damageStickers", 
    "set_disabledSwitches", 
    "set_dotEffect", 
    "set_engineMode", 
    "set_enhancements", 
    "set_gunAnglesPacked", 
    "set_health", 
    "set_isBlockingCapture", 
    "set_isCrewActive", 
    "set_isHidden", 
    "set_isSpeedCapturing", 
    "set_isStrafing", 
    "set_onRespawnReloadTimeFactor", 
    "set_perks", 
    "set_perksRibbonNotify", 
    "set_postmortemViewPointName", 
    "set_publicInfo", 
    "set_publicStateModifiers", 
    "set_quickShellChangerFactor", 
    "set_remoteCamera", 
    "set_setups", 
    "set_setupsIndexes", 
    "set_siegeState", 
    "set_steeringAngles", 
    "set_stunInfo", 
    "set_vehPostProgression", 
    "set_wheelsScroll", 
    "set_wheelsState", 
    "show", 
    "showAmmoBayEffect", 
    "showCollisionEffect", 
    "showDamageFromExplosion", 
    "showDamageFromShot", 
    "showRammingEffect", 
    "showShooting", 
    "showSplashHitEffect", 
    "showVehicleCollisionEffect", 
    "speedInfo", 
    "startGUIVisual", 
    "startVisual", 
    "stopGUIVisual", 
    "stopVisual", 
    "turnoffThrottle", 
    "twinGunIndexes", 
    "typeCompDescr", 
    "updateLaserSight", 
    "updateStunInfo", 
    "updateTimeBetweenShots", 
    "wheelsScrollFilters", 
    "wheelsScrollSmoothed", 
    "wheelsSteeringFilters", 
    "wheelsSteeringSmoothed"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "cgf_script.entity_dyn_components.BWEntitiyComponentTracker", 
    "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent"
  ]
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__checkDelayedRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Timers and Scheduling, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__getCollisionComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__getDynamicImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed, maxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__getImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__initAdditionalFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__logVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, logger, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__onActivateAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Vehicle Customization, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appearance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Vehicle Customization, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__onCreateAppearanceComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Vehicle Customization, Visual Effects, Entities and Components, User Interface

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__onVehicleDeath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__onVehicleInfoAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Vehicles, Visual Effects

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__resetAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Vehicle Customization, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__setDamageStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Timers and Scheduling, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__showDynamicCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__showStaticCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__startWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles, Vehicle Physics and Movement

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__stopExtras

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__stopWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles, Vehicle Physics and Movement

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__updateCachedStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, endTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__updateModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, addedExtras, removedExtras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle._isDestructibleMayBeBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.activeGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.addCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Camera and View, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.addModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Battle Logic, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.calcMaxComponentIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.cameraTargetMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Camera and View, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.changeVehicleExtrasSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraName, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.collideSegmentExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startPoint, endPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Localization and Text, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.confirmTurretDetachment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Turrets and Guns, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.deferredRespawnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleObj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.delModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.drawEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.dualGunIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Events and Handlers, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.getAimParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.getBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.getDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnCompactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.getExtraHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Localization and Text, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.getGunBurstParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.getMasterVehID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.getMatinfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex, matKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.getOptionalDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.getServerGunAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Client-Server Communication, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.getSiegeSwitchTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.getSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles, Vehicle Physics and Movement

### grinch.cgf.ui_veh_status_effects.Vehicle.getStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.getVehicleMechanicComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.getVseContextInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contextName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Localization and Text, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.hasMovingFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.hasSpeedometer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles, Vehicle Physics and Movement

### grinch.cgf.ui_veh_status_effects.Vehicle.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.isEnteringWorld

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.isMainMultiGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.isOnFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.isPitchHullAimingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Aiming and Accuracy, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.isPlayerTeam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.isPostmortemViewPointDefined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, User Interface, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles, Vehicle Physics and Movement

### grinch.cgf.ui_veh_status_effects.Vehicle.isTurretDetached

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Turrets and Guns, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.isTurretDetachmentConfirmationNeeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Turrets and Guns, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.isTurretMarkedForDetachment

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Turrets and Guns, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.label

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.notifyInputKeysDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, movementDir, rotationDir, handbrakeFired)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Events and Handlers, Controls and Input, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.onActiveDualGunChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dualGunIndex, switchTimes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.onArenaDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.onDebuffEffectApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, applied)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.onDynamicComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, User Interface

### grinch.cgf.ui_veh_status_effects.Vehicle.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.onExtraHitted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.onHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.onPushed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, z)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.onStaticCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.onVehiclePickup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.quickShellChangerIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.refreshNationalVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Sound and Audio, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.removeCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Camera and View, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.removeEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.resetProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.respawnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_burnoutLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_crewCompactDescrs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Crew and Skills, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_customRoleSlotTypeId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_damageStickers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Timers and Scheduling, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_disabledSwitches

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_dotEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_engineMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_enhancements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_gunAnglesPacked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_health

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_isBlockingCapture

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_isCrewActive

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Crew and Skills, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_isHidden

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_isSpeedCapturing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles, Vehicle Physics and Movement

### grinch.cgf.ui_veh_status_effects.Vehicle.set_isStrafing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_onRespawnReloadTimeFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _None)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_perks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Crew and Skills, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_perksRibbonNotify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Crew and Skills, Visual Effects, Events and Handlers, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_postmortemViewPointName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, User Interface, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_publicInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_publicStateModifiers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_quickShellChangerFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_remoteCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_setups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_setupsIndexes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_siegeState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_steeringAngles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_stunInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_vehPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Progression and Economy, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_wheelsScroll

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.set_wheelsState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.showAmmoBayEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.showCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.showDamageFromExplosion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Damage and Destruction, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.showDamageFromShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.showRammingEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, speedDiff, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.showShooting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.showSplashHitEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectsIndex, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.showVehicleCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.speedInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles, Vehicle Physics and Movement

### grinch.cgf.ui_veh_status_effects.Vehicle.startGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.startVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.stopGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.stopVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.turnoffThrottle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.twinGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.typeCompDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.updateLaserSight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isTakesAim, beamMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.updateStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.updateTimeBetweenShots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.wheelsScrollFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.wheelsScrollSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.wheelsSteeringFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects.Vehicle.wheelsSteeringSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

**Additional Topics:** Visual Effects, Vehicles

### grinch.cgf.ui_veh_status_effects._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Visual Effects, Logging and Diagnostics

### grinch.cgf.ui_veh_status_effects._setupExpirableCmp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (expirableCmp, expirableGO, spaceID, playerAvatar)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects

### grinch.cgf.ui_veh_status_effects.getVehicleFromGO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceID, gameObject)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Vehicles

## Relationships

- grinch.cgf.ui_veh_status_effects.ExpirableBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.ExpirableBase - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.ExpirableBase.startTime (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.ExpirableBase - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.ExpirableBase.hasBeenChanged (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.ExpirableBase - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.ExpirableBase.endTime (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.ExpirableBase - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.ExpirableBase.dynComponentName (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchHudGrinchHealingInterruptedStatusEffectSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.GrinchHudGrinchHealingInterruptedStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GrinchHudGrinchHealingInterruptedStatusEffectSystem.commonUpdate (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchHudGrinchHealingInterruptedStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GrinchHudGrinchHealingInterruptedStatusEffectSystem._updateHealingInterrupt (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchHudGrinchHealingInterruptedStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GrinchHudGrinchHealingInterruptedStatusEffectSystem.periodUpdate (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.ExpirableGrinchSonarRevealed - **INHERITS** -> grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.GrinchDynComponentTrackerSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.GrinchDynComponentTrackerSystem - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GrinchDynComponentTrackerSystem.periodUpdate (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchDynComponentTrackerSystem - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GrinchDynComponentTrackerSystem.commonUpdate (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchDynComponentTrackerSystem - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GrinchDynComponentTrackerSystem._onUpdate (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- grinch.cgf.ui_veh_status_effects.ExpirableChasedByMissile - **INHERITS** -> grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- grinch.cgf.ui_veh_status_effects.Vehicle - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.Vehicle - **INHERITS** -> cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.Vehicle - **INHERITS** -> vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_remoteCamera (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.show (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.stopGUIVisual (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.Vehicle.hasSpeedometer (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.showDamageFromShot (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.resetProperties (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_dotEffect (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.getMasterVehID (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.Vehicle.speedInfo (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.showSplashHitEffect (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.onExtraHitted (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_health (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_enhancements (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.showCollisionEffect (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.startGUIVisual (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.getSpeed (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_engineMode (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.getStunInfo (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.Vehicle.isPlayerTeam (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.reload (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_publicInfo (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_perks (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_vehPostProgression (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.showRammingEffect (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.Vehicle.isMainMultiGun (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_damageStickers (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.collideSegmentExt (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.onVehiclePickup (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.Vehicle.label (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.getDescr (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_setupsIndexes (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.Vehicle.twinGunIndexes (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_setups (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.addModel (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.onStaticCollision (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.getVseContextInstance (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_stunInfo (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.respawnVehicle (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_burnoutLevel (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_disabledSwitches (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_isCrewActive (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_wheelsScroll (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.turnoffThrottle (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.Vehicle.isTurretDetached (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.getMatinfo (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.getAimParams (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.getExtraHitPoint (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.onEnterWorld (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.Vehicle.maxHealth (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_isStrafing (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.delModel (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.getServerGunAngles (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.Vehicle.hasMovingFlags (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.isAlive (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.stopVisual (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.removeCameraCollider (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.showShooting (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.startVisual (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.Vehicle.dualGunIndex (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.onArenaDestroyed (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.onPushed (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.isOnFire (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_steeringAngles (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.onHealthChanged (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.updateStunInfo (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_siegeState (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.addCameraCollider (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.getGunBurstParams (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.Vehicle.isScout (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.Vehicle.activeGunIndexes (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.Vehicle.isWheeledTech (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.Vehicle.typeCompDescr (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_isHidden (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_wheelsState (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.refreshNationalVoice (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.Vehicle.events (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.updateLaserSight (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.removeEdge (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.getBounds (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.Vehicle.battleModifiers (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.drawEdge (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.Vehicle.isEnteringWorld (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.onLeaveWorld (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.onDestroy (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.Vehicle.getOptionalDevices (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem.update (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem._resetIncomingMissiles (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem.onMappingLoaded (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem._hideStatusEffect (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem.onMappingUnloaded (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem._onMissileActivated (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem._isPlayerVehicle (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem._onVehicleKilled (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem._onMissileRemoved (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects - **IMPORTS** -> logging (Runtime module namespace reference)
- grinch.cgf.ui_veh_status_effects - **IMPORTS** -> grinch.gui.battle_control.grinch_battle_constants (Runtime module namespace reference)
- grinch.cgf.ui_veh_status_effects.ExpirableGrinchSonarMarked - **INHERITS** -> grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects - **IMPORTS** -> gui.battle_control.battle_constants (Runtime module namespace reference)
- grinch.cgf.ui_veh_status_effects.GameObject - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.GameObject - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.GameObject.INVALID_GAME_OBJECT (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.GameObject - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.GameObject.valid (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.GameObject - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.GameObject.isStatic (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.GameObject - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.GameObject.spaceID (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.GameObject - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GameObject.activate (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GameObject - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.GameObject.id (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.GameObject - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.GameObject.uuid (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.GameObject - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.GameObject.index (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.GameObject - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.GameObject.name (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.GameObject - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GameObject.hasComponent (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GameObject - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GameObject.deactivate (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GameObject - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GameObject.findRead (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GameObject - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GameObject.componentNames (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GameObject - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GameObject.removeComponent (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GameObject - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.GameObject.version (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.GameObject - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.GameObject.isActive (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.GameObject - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GameObject.destroy (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GameObject - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GameObject.findWrite (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GameObject - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GameObject.assignComponent (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects - **IMPORTS** -> grinch.cgf.sound_helpers (Runtime module namespace reference)
- grinch.cgf.ui_veh_status_effects - **IMPORTS** -> CGF (Runtime module namespace reference)
- grinch.cgf.ui_veh_status_effects - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.cgf.ui_veh_status_effects.ExpirableHealingInterrupted - **INHERITS** -> grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.ExpirableGrinchGlue - **INHERITS** -> grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.ExpirableGrinchFrost - **INHERITS** -> grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem.commonUpdate (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem.periodUpdate (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem._showStatusEffect (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem._onRemoveComponent (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem._setupAndShowStatusEffect (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem._checkAndShowStatusEffect (Runtime class dictionary)