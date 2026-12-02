# battle_royale.abilities.self_buff

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.abilities.self_buff
- **Objects:** 61
- **Updated:** 2026-12-02 10:57:32

## Objects

### battle_royale.abilities.self_buff

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/abilities/self_buff.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "ComponentProperty", 
    "GenericComponents", 
    "IBattleSessionProvider", 
    "IS_CLIENT", 
    "List", 
    "SelfBuffComponent", 
    "SelfBuffNodeComponent", 
    "SelfBuffSystem", 
    "UpgradeInProgressComponent", 
    "VehicleSelfBuffComponent", 
    "_GUN_LENGTH_RANGES", 
    "absolute_import", 
    "dependency", 
    "getEffectSuffixForGunLength", 
    "loadAppearancePrefab", 
    "registerComponent", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.self_buff.ComponentProperty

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

### battle_royale.abilities.self_buff.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.self_buff.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.self_buff.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.self_buff.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.self_buff.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.self_buff.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.self_buff.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.self_buff.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.self_buff.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.self_buff.IBattleSessionProvider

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

### battle_royale.abilities.self_buff.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.self_buff.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battle_royale.abilities.self_buff.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battle_royale.abilities.self_buff.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.self_buff.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.self_buff.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.self_buff.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.self_buff.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.self_buff.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.self_buff.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.self_buff.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### battle_royale.abilities.self_buff.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Social Features and Communication

### battle_royale.abilities.self_buff.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Security and Validation, Vehicles

### battle_royale.abilities.self_buff.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.self_buff.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### battle_royale.abilities.self_buff.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.self_buff.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battle_royale.abilities.self_buff.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battle_royale.abilities.self_buff.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.self_buff.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battle_royale.abilities.self_buff.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.self_buff.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### battle_royale.abilities.self_buff.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_royale.abilities.self_buff.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles

### battle_royale.abilities.self_buff.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.self_buff.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.self_buff.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_royale.abilities.self_buff.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.self_buff.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_royale.abilities.self_buff.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.self_buff.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_royale.abilities.self_buff.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### battle_royale.abilities.self_buff.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_royale.abilities.self_buff.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles

### battle_royale.abilities.self_buff.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### battle_royale.abilities.self_buff.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### battle_royale.abilities.self_buff.List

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

### battle_royale.abilities.self_buff.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.List"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.self_buff.SelfBuffComponent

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

### battle_royale.abilities.self_buff.SelfBuffNodeComponent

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

### battle_royale.abilities.self_buff.SelfBuffSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "Reactions", 
    "SelfBuffNodeAccess", 
    "UpgradeDeactivated", 
    "VehicleSelfBuffActivated", 
    "_SelfBuffSystem__guiSessionProvider", 
    "_SelfBuffSystem__launch", 
    "_SelfBuffSystem__setupVFX", 
    "inBattleUpgradeCompleted", 
    "update", 
    "visualizeSelfBuff"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.self_buff.SelfBuffSystem._SelfBuffSystem__launch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleSelfBuffComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.SelfBuffSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.self_buff.SelfBuffSystem._SelfBuffSystem__setupVFX

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeGO, appearance, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.SelfBuffSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.self_buff.SelfBuffSystem.inBattleUpgradeCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleSelfBuffComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.SelfBuffSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.self_buff.SelfBuffSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.SelfBuffSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.self_buff.SelfBuffSystem.visualizeSelfBuff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleSelfBuffComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.SelfBuffSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.self_buff.UpgradeInProgressComponent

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

### battle_royale.abilities.self_buff.VehicleSelfBuffComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "EQUIPMENT_NAME", 
    "_VehicleSelfBuffComponent__MARKER_ID", 
    "_VehicleSelfBuffComponent__TIMER_VIEW_ID", 
    "_getDuration", 
    "_updateTimer"
  ], 
  "bases": [
    "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### battle_royale.abilities.self_buff.VehicleSelfBuffComponent._getDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.VehicleSelfBuffComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### battle_royale.abilities.self_buff.VehicleSelfBuffComponent._updateTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.self_buff.VehicleSelfBuffComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### battle_royale.abilities.self_buff.getEffectSuffixForGunLength

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rangeMap, appearance)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battle_royale.abilities.self_buff.loadAppearancePrefab

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### battle_royale.abilities.self_buff.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- battle_royale.abilities.self_buff - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- battle_royale.abilities.self_buff.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.self_buff.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.abilities.self_buff.ComponentProperty.index (Runtime property descriptor)
- battle_royale.abilities.self_buff.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.abilities.self_buff.ComponentProperty.name (Runtime property descriptor)
- battle_royale.abilities.self_buff.ComponentProperty - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.ComponentProperty.applyIndex (Runtime class dictionary)
- battle_royale.abilities.self_buff.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.abilities.self_buff.ComponentProperty.ownerName (Runtime property descriptor)
- battle_royale.abilities.self_buff.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.abilities.self_buff.ComponentProperty.metadata (Runtime property descriptor)
- battle_royale.abilities.self_buff.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- battle_royale.abilities.self_buff.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- battle_royale.abilities.self_buff.List - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.List._gorg (Runtime class dictionary)
- battle_royale.abilities.self_buff - **IMPORTS** -> CGF (Runtime module namespace reference)
- battle_royale.abilities.self_buff.SelfBuffComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.self_buff - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.abilities.self_buff.UpgradeInProgressComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.self_buff.SelfBuffSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- battle_royale.abilities.self_buff.SelfBuffSystem - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.SelfBuffSystem.inBattleUpgradeCompleted (Runtime class dictionary)
- battle_royale.abilities.self_buff.SelfBuffSystem - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.SelfBuffSystem.visualizeSelfBuff (Runtime class dictionary)
- battle_royale.abilities.self_buff.SelfBuffSystem - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.SelfBuffSystem.update (Runtime class dictionary)
- battle_royale.abilities.self_buff.SelfBuffSystem - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.SelfBuffSystem._SelfBuffSystem__launch (Runtime class dictionary)
- battle_royale.abilities.self_buff.SelfBuffSystem - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.SelfBuffSystem._SelfBuffSystem__setupVFX (Runtime class dictionary)
- battle_royale.abilities.self_buff.VehicleSelfBuffComponent - **INHERITS** -> VehicleAbilityBaseComponent.VehicleAbilityBaseComponent (Runtime class __bases__)
- battle_royale.abilities.self_buff.VehicleSelfBuffComponent - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.VehicleSelfBuffComponent._getDuration (Runtime class dictionary)
- battle_royale.abilities.self_buff.VehicleSelfBuffComponent - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.VehicleSelfBuffComponent._updateTimer (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.self_buff.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.self_buff.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.self_buff.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.self_buff.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.self_buff.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.self_buff.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.abilities.self_buff.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.self_buff.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.abilities.self_buff - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- battle_royale.abilities.self_buff.SelfBuffNodeComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.self_buff - **IMPORTS** -> BigWorld (Runtime module namespace reference)