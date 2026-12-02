# battle_royale.abilities.corroding_shot_preparing

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.abilities.corroding_shot_preparing
- **Objects:** 60
- **Updated:** 2026-12-02 10:57:32

## Objects

### battle_royale.abilities.corroding_shot_preparing

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/abilities/corroding_shot_preparing.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "CorrodingShotPreparingComponent", 
    "CorrodingShotPreparingNodeComponent", 
    "CorrodingShotPreparingSystem", 
    "GenericComponents", 
    "IBattleSessionProvider", 
    "IS_CLIENT", 
    "List", 
    "UpgradeInProgressComponent", 
    "VehicleCorrodingShotPreparingComponent", 
    "_GUN_EFFECT_OFFSET", 
    "_GUN_LENGTH_RANGES", 
    "absolute_import", 
    "dependency", 
    "getEffectSuffixForGunLength", 
    "loadAppearancePrefab", 
    "math_utils", 
    "registerComponent", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.ComponentProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.corroding_shot_preparing.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.corroding_shot_preparing.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.corroding_shot_preparing.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.corroding_shot_preparing.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.corroding_shot_preparing.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "gunNode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingNodeComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "effectPathTemplate", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BattleUpgradeDeactivated", 
    "Reactions", 
    "VehicleShotActivated", 
    "VehicleShotDeactivated", 
    "_CorrodingShotPreparingSystem__guiSessionProvider", 
    "_CorrodingShotPreparingSystem__launch", 
    "_CorrodingShotPreparingSystem__setupVFX", 
    "inBattleUpgradeCompleted", 
    "stopVisualizeAbility", 
    "update", 
    "visualizeAbility"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem._CorrodingShotPreparingSystem__launch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleAbilityComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem._CorrodingShotPreparingSystem__setupVFX

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeGO, vehicle, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem.inBattleUpgradeCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleAbilityComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem.stopVisualizeAbility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem.visualizeAbility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleAbilityComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider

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

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Social Features and Communication

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Security and Validation, Vehicles

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### battle_royale.abilities.corroding_shot_preparing.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.List"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.UpgradeInProgressComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.corroding_shot_preparing.VehicleCorrodingShotPreparingComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "EQUIPMENT_NAME"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### battle_royale.abilities.corroding_shot_preparing.getEffectSuffixForGunLength

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rangeMap, appearance)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.loadAppearancePrefab

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### battle_royale.abilities.corroding_shot_preparing.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- battle_royale.abilities.corroding_shot_preparing.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- battle_royale.abilities.corroding_shot_preparing.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- battle_royale.abilities.corroding_shot_preparing.List - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.List._gorg (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.VehicleCorrodingShotPreparingComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- battle_royale.abilities.corroding_shot_preparing.UpgradeInProgressComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingNodeComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.corroding_shot_preparing - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- battle_royale.abilities.corroding_shot_preparing.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.corroding_shot_preparing.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.abilities.corroding_shot_preparing.ComponentProperty.index (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.abilities.corroding_shot_preparing.ComponentProperty.name (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.ComponentProperty - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.ComponentProperty.applyIndex (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.abilities.corroding_shot_preparing.ComponentProperty.ownerName (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.abilities.corroding_shot_preparing.ComponentProperty.metadata (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing - **IMPORTS** -> math_utils (Runtime module namespace reference)
- battle_royale.abilities.corroding_shot_preparing - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.abilities.corroding_shot_preparing - **IMPORTS** -> CGF (Runtime module namespace reference)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem.inBattleUpgradeCompleted (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem._CorrodingShotPreparingSystem__setupVFX (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem._CorrodingShotPreparingSystem__launch (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem.update (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem.stopVisualizeAbility (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem - **DECLARES_METHOD** -> battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem.visualizeAbility (Runtime class dictionary)