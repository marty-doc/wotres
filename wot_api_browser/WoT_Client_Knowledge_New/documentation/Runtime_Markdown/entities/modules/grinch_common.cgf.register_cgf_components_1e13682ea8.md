# grinch_common.cgf.register_cgf_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/grinch_common.cgf.register_cgf_components
- **Objects:** 77
- **Updated:** 2026-12-02 11:00:33

## Objects

### grinch_common.cgf.register_cgf_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/common/grinch_common/cgf/register_cgf_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 62, 
  "attribute_names": [
    "AwaitingFreezingComponent", 
    "BigPresentDeliverableComponent", 
    "DeliveredPresentComponent", 
    "ExplosionAreaTriggerComponent", 
    "GrinchAnnouncementCooldownComponent", 
    "GrinchBaseTurretComponent", 
    "GrinchBaseTurretSpawnTarget", 
    "GrinchBigPresentSpawnTarget", 
    "GrinchBotSpawnTarget", 
    "GrinchCaptureRewardSpawnTarget", 
    "GrinchChainedActivationComponent", 
    "GrinchChainedActivationControllerComponent", 
    "GrinchCommonCGFSystems", 
    "GrinchDefenceTurretEmplacement", 
    "GrinchFreezingConfigComponent", 
    "GrinchFreezingTriggerComponent", 
    "GrinchHealZoneConfigComponent", 
    "GrinchHealZoneTriggerComponent", 
    "GrinchHealingBaseComponent", 
    "GrinchMissileCollisionComponent", 
    "GrinchMissileLauncherComponent", 
    "GrinchMissileLauncherStateComponent", 
    "GrinchNavmeshPositionHolderComponent", 
    "GrinchNavmeshPositionTrackerComponent", 
    "GrinchPointPenalty", 
    "GrinchPresentCenterSpawnTarget", 
    "GrinchPresentCoreSpawnTarget", 
    "GrinchPresentEarlygameSpawnTarget", 
    "GrinchPresentEarlygameSpawnTargetA", 
    "GrinchPresentEarlygameSpawnTargetB", 
    "GrinchPresentEarlygameSpawnTargetC", 
    "GrinchPresentInAbyss", 
    "GrinchPresentIslandSpawnTarget", 
    "GrinchPresentLategameSpawnTarget", 
    "GrinchPresentMidgameSpawnTarget", 
    "GrinchPresentOutskirtSpawnTarget", 
    "GrinchSnowstormTarget", 
    "GrinchSnowstormTriggerComponent", 
    "GrinchSonarComponent", 
    "GrinchSonarTriggerComponent", 
    "GrinchTeamComponent", 
    "GrinchTrackerComponent", 
    "GrinchVulnerabilityConfigComponent", 
    "HomebaseComponent", 
    "IsAtHealBaseComponent", 
    "IsAtHomebaseComponent", 
    "MissilePivotPoint", 
    "OnMissileDisappearComponent", 
    "PresentDeliverableComponent", 
    "PresentDeliveryAreaTriggerComponent", 
    "PresentPickupAreaTriggerComponent", 
    "PresentSunflowerHolder", 
    "PresentSunflowerSeed", 
    "StolenPresentsComponent", 
    "absolute_import", 
    "registerModule"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "addAttacker", 
    "category", 
    "cleanup", 
    "domain", 
    "editorTitle", 
    "extractAttackers", 
    "getAttackersData", 
    "getCreationTime", 
    "getCurrentAttacker", 
    "hasAttackers", 
    "isValid", 
    "iterAttackersData", 
    "removeAttacker"
  ], 
  "bases": [
    "grinch_common.grinch_freezer.IAttacked"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.addAttacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerId, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.cleanup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.extractAttackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.getAttackersData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.getCreationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.getCurrentAttacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.hasAttackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.iterAttackersData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.removeAttacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.BigPresentDeliverableComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "amount", 
    "editorTitle"
  ], 
  "bases": [
    "grinch_common.cgf.presents.DeliverableComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.DeliveredPresentComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "amount", 
    "base", 
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.ExplosionAreaTriggerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "maxDamage", 
    "maxDamageRange", 
    "minDamage", 
    "ownerID", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchAnnouncementCooldownComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchBaseTurretComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editor", 
    "editorTitle", 
    "pointName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Turrets and Guns

### grinch_common.cgf.register_cgf_components.GrinchBaseTurretSpawnTarget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editor", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Turrets and Guns

### grinch_common.cgf.register_cgf_components.GrinchBigPresentSpawnTarget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchBotSpawnTarget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchCaptureRewardSpawnTarget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch_common.cgf.register_cgf_components.GrinchChainedActivationComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "order"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchChainedActivationControllerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "duration", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchCommonCGFSystems

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### grinch_common.cgf.register_cgf_components.GrinchDefenceTurretEmplacement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Turrets and Guns

### grinch_common.cgf.register_cgf_components.GrinchFreezingConfigComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "category", 
    "debuffDuration", 
    "domain", 
    "editorTitle", 
    "factorNames", 
    "factorOperations", 
    "factorValues", 
    "freezeDamage", 
    "freezingTime", 
    "getFactorFullData", 
    "ownerVehId", 
    "team"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### grinch_common.cgf.register_cgf_components.GrinchFreezingConfigComponent.getFactorFullData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.register_cgf_components.GrinchFreezingConfigComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### grinch_common.cgf.register_cgf_components.GrinchFreezingTriggerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchHealZoneConfigComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "blockers", 
    "category", 
    "domain", 
    "editorTitle", 
    "factorNames", 
    "factorOperations", 
    "factorValues", 
    "getFactors", 
    "healAmount", 
    "ownerID", 
    "team"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Resources and Configuration

### grinch_common.cgf.register_cgf_components.GrinchHealZoneConfigComponent.getFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.register_cgf_components.GrinchHealZoneConfigComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Resources and Configuration

### grinch_common.cgf.register_cgf_components.GrinchHealZoneTriggerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "addAffectedVehicle", 
    "affectedVehicles", 
    "category", 
    "domain", 
    "editorTitle", 
    "removeAffectedVehicle", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### grinch_common.cgf.register_cgf_components.GrinchHealZoneTriggerComponent.addAffectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.register_cgf_components.GrinchHealZoneTriggerComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Vehicles

### grinch_common.cgf.register_cgf_components.GrinchHealZoneTriggerComponent.affectedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.register_cgf_components.GrinchHealZoneTriggerComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Vehicles

### grinch_common.cgf.register_cgf_components.GrinchHealZoneTriggerComponent.removeAffectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.register_cgf_components.GrinchHealZoneTriggerComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Vehicles

### grinch_common.cgf.register_cgf_components.GrinchHealingBaseComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchMissileCollisionComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchMissileLauncherComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "category", 
    "currentState", 
    "domain", 
    "editorTitle", 
    "setState", 
    "updateVisual"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchMissileLauncherComponent.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.register_cgf_components.GrinchMissileLauncherComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchMissileLauncherComponent.updateVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, targetingComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.register_cgf_components.GrinchMissileLauncherComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchMissileLauncherStateComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "state"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchNavmeshPositionHolderComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "girth", 
    "holderVehicleID", 
    "lastActualPosition", 
    "lastNavmeshValidPosition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### grinch_common.cgf.register_cgf_components.GrinchNavmeshPositionTrackerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "girth", 
    "lastNavmeshValidPosition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Vehicle Physics and Movement

### grinch_common.cgf.register_cgf_components.GrinchPointPenalty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "points"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchPresentCenterSpawnTarget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchPresentCoreSpawnTarget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchPresentEarlygameSpawnTarget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchPresentEarlygameSpawnTargetA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchPresentEarlygameSpawnTargetB

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchPresentEarlygameSpawnTargetC

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchPresentInAbyss

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchPresentIslandSpawnTarget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchPresentLategameSpawnTarget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchPresentMidgameSpawnTarget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchPresentOutskirtSpawnTarget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchSnowstormTarget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchSnowstormTriggerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchSonarComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchSonarTriggerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchTeamComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "team"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.GrinchTrackerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### grinch_common.cgf.register_cgf_components.GrinchVulnerabilityConfigComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "activationDelay", 
    "blockers", 
    "category", 
    "debuffDuration", 
    "domain", 
    "editorTitle", 
    "ownerId", 
    "receivedDamageFactor", 
    "startingDamage", 
    "team"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### grinch_common.cgf.register_cgf_components.HomebaseComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "team"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.IsAtHealBaseComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.IsAtHomebaseComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "base", 
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.MissilePivotPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.OnMissileDisappearComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "editorTitle", 
    "linkedComponent", 
    "prefab", 
    "useTransform"
  ], 
  "bases": [
    "grinch_common.cgf.common_components.OnLinkedDisappearPrefabSpawner"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.PresentDeliverableComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "amount", 
    "editorTitle"
  ], 
  "bases": [
    "grinch_common.cgf.presents.DeliverableComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.PresentDeliveryAreaTriggerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.PresentPickupAreaTriggerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.PresentSunflowerHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "acquire", 
    "category", 
    "count", 
    "domain", 
    "editorTitle", 
    "radius", 
    "release"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.PresentSunflowerHolder.acquire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, root)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.register_cgf_components.PresentSunflowerHolder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.PresentSunflowerHolder.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.register_cgf_components.PresentSunflowerHolder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.PresentSunflowerSeed

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.StolenPresentsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "amount", 
    "amountBig", 
    "category", 
    "domain", 
    "editorTitle", 
    "increment", 
    "incrementBig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.StolenPresentsComponent.increment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.register_cgf_components.StolenPresentsComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.StolenPresentsComponent.incrementBig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.register_cgf_components.StolenPresentsComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.register_cgf_components.registerModule

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

registerModule(arg0: BW::ScriptType) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- grinch_common.cgf.register_cgf_components.GrinchMissileLauncherComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchMissileLauncherComponent - **DECLARES_METHOD** -> grinch_common.cgf.register_cgf_components.GrinchMissileLauncherComponent.updateVisual (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.GrinchMissileLauncherComponent - **DECLARES_METHOD** -> grinch_common.cgf.register_cgf_components.GrinchMissileLauncherComponent.setState (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.IsAtHealBaseComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchDefenceTurretEmplacement - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchHealZoneConfigComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchHealZoneConfigComponent - **DECLARES_METHOD** -> grinch_common.cgf.register_cgf_components.GrinchHealZoneConfigComponent.getFactors (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.GrinchChainedActivationControllerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.PresentPickupAreaTriggerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchMissileCollisionComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchPointPenalty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchBotSpawnTarget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.OnMissileDisappearComponent - **INHERITS** -> grinch_common.cgf.common_components.OnLinkedDisappearPrefabSpawner (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchHealZoneTriggerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchHealZoneTriggerComponent - **DECLARES_METHOD** -> grinch_common.cgf.register_cgf_components.GrinchHealZoneTriggerComponent.addAffectedVehicle (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.GrinchHealZoneTriggerComponent - **DECLARES_METHOD** -> grinch_common.cgf.register_cgf_components.GrinchHealZoneTriggerComponent.affectedVehicles (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.GrinchHealZoneTriggerComponent - **DECLARES_METHOD** -> grinch_common.cgf.register_cgf_components.GrinchHealZoneTriggerComponent.removeAffectedVehicle (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.DeliveredPresentComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.MissilePivotPoint - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.BigPresentDeliverableComponent - **INHERITS** -> grinch_common.cgf.presents.DeliverableComponent (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchTrackerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchSonarComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchPresentIslandSpawnTarget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchTeamComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchFreezingConfigComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchFreezingConfigComponent - **DECLARES_METHOD** -> grinch_common.cgf.register_cgf_components.GrinchFreezingConfigComponent.getFactorFullData (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.GrinchChainedActivationComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent - **INHERITS** -> grinch_common.grinch_freezer.IAttacked (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent - **DECLARES_METHOD** -> grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.extractAttackers (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent - **DECLARES_METHOD** -> grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.hasAttackers (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent - **DECLARES_METHOD** -> grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.isValid (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent - **DECLARES_METHOD** -> grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.getCreationTime (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent - **DECLARES_METHOD** -> grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.getAttackersData (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent - **DECLARES_METHOD** -> grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.addAttacker (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent - **DECLARES_METHOD** -> grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.iterAttackersData (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent - **DECLARES_METHOD** -> grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.getCurrentAttacker (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent - **DECLARES_METHOD** -> grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.cleanup (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent - **DECLARES_METHOD** -> grinch_common.cgf.register_cgf_components.AwaitingFreezingComponent.removeAttacker (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.GrinchAnnouncementCooldownComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchNavmeshPositionTrackerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchFreezingTriggerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchVulnerabilityConfigComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchSnowstormTarget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.StolenPresentsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.StolenPresentsComponent - **DECLARES_METHOD** -> grinch_common.cgf.register_cgf_components.StolenPresentsComponent.incrementBig (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.StolenPresentsComponent - **DECLARES_METHOD** -> grinch_common.cgf.register_cgf_components.StolenPresentsComponent.increment (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.GrinchPresentInAbyss - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchPresentEarlygameSpawnTargetC - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchPresentEarlygameSpawnTargetB - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchPresentEarlygameSpawnTargetA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchBaseTurretSpawnTarget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchSonarTriggerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchBaseTurretComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.IsAtHomebaseComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchPresentCoreSpawnTarget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.HomebaseComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.PresentDeliveryAreaTriggerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchBigPresentSpawnTarget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchCaptureRewardSpawnTarget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchHealingBaseComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.PresentSunflowerHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.PresentSunflowerHolder - **DECLARES_METHOD** -> grinch_common.cgf.register_cgf_components.PresentSunflowerHolder.acquire (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.PresentSunflowerHolder - **DECLARES_METHOD** -> grinch_common.cgf.register_cgf_components.PresentSunflowerHolder.release (Runtime class dictionary)
- grinch_common.cgf.register_cgf_components.GrinchSnowstormTriggerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchPresentMidgameSpawnTarget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchPresentEarlygameSpawnTarget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchPresentCenterSpawnTarget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchMissileLauncherStateComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.ExplosionAreaTriggerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.PresentSunflowerSeed - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchNavmeshPositionHolderComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchPresentLategameSpawnTarget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.GrinchPresentOutskirtSpawnTarget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.register_cgf_components.PresentDeliverableComponent - **INHERITS** -> grinch_common.cgf.presents.DeliverableComponent (Runtime class __bases__)