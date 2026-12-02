# grinch.cgf.register_cgf_systems

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch.cgf.register_cgf_systems
- **Objects:** 185
- **Updated:** 2026-12-02 11:00:11

## Objects

### grinch.cgf.register_cgf_systems

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/cgf/register_cgf_systems.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 65, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "CGF", 
    "ConditionalSound2D", 
    "ConditionalSound3D", 
    "ExpirableChasedByMissile", 
    "ExpirableGrinchFrost", 
    "ExpirableGrinchGlue", 
    "ExpirableGrinchSonarMarked", 
    "ExpirableGrinchSonarRevealed", 
    "ExpirableHealingInterrupted", 
    "ExpirableRage", 
    "ExpirableStealth", 
    "ExpirableUndead", 
    "GameplayEnterSoundSystem", 
    "GiftPickupAndDeliverSoundSystem", 
    "GrinchBaseHealingComponent", 
    "GrinchBaseHealingSystem", 
    "GrinchCapturableMinimapMarker", 
    "GrinchCapturablePointComponent", 
    "GrinchClientCGFSystems", 
    "GrinchDartStunMarker", 
    "GrinchDartStunnedVehicleStatusEffectSystem", 
    "GrinchDeployMarker", 
    "GrinchDynComponentTrackerSystem", 
    "GrinchFrozenEffectSystem", 
    "GrinchHomebaseMarker", 
    "GrinchHudCapturablePointSystem", 
    "GrinchHudChasedByMissileVehicleStatusEffectSystem", 
    "GrinchHudDeployMarkerSystem", 
    "GrinchHudGrinchHealingInterruptedStatusEffectSystem", 
    "GrinchHudHomebaseMarkerSystem", 
    "GrinchHudMarkerSystem", 
    "GrinchHudMinimapSystem", 
    "GrinchHudRageUndeadMarkerSystem", 
    "GrinchMinimapMarker", 
    "GrinchMusicSystem", 
    "GrinchRageSystem", 
    "GrinchRageUndeadMarker", 
    "GrinchSonarMarkedEffectSystem", 
    "GrinchSonarMarker", 
    "GrinchSonarRevealEffectSystem", 
    "GrinchStealthSystem", 
    "GrinchUndeadSystem", 
    "GrinchVehicleStatusEffectSystem", 
    "LanguageSwitchSystem", 
    "MissileLauncherSystem", 
    "PresentCarrySystem", 
    "PresentComponent", 
    "PresentStackComponent", 
    "RocketAccelerationAbilityStateListener", 
    "SnowstormHintSystem", 
    "SoundComponentSystem", 
    "SoundNotification", 
    "VehicleSound", 
    "_grinchPredicate", 
    "_presentCarryPredicate", 
    "absolute_import", 
    "makeComponentOnParamsPredicate", 
    "registerModule"
  ]
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.ARENA_BONUS_TYPE_CAPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "GRINCH", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "arena_bonus_type_caps.ARENA_BONUS_TYPE_CAPS", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Platform and System Integration

### grinch.cgf.register_cgf_systems.ARENA_BONUS_TYPE_CAPS._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Platform and System Integration

### grinch.cgf.register_cgf_systems.ConditionalSound2D

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "conditions", 
    "editorTitle", 
    "onEnterSound", 
    "onExitSound"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### grinch.cgf.register_cgf_systems.ConditionalSound3D

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "conditions", 
    "editorTitle", 
    "onEnterSound", 
    "onExitSound"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### grinch.cgf.register_cgf_systems.ExpirableChasedByMissile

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

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.ExpirableGrinchFrost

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

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.ExpirableGrinchGlue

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

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.ExpirableGrinchSonarMarked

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

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.ExpirableGrinchSonarRevealed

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

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.ExpirableHealingInterrupted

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

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.ExpirableRage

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

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.ExpirableStealth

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

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.ExpirableUndead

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

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.GameplayEnterSoundSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "Reactions", 
    "_GRINCH_GAMEPLAY_EXIT", 
    "_GRINCH_VO_PREBATTLE", 
    "_GameplayEnterSoundSystem__onArenaPeriodChange", 
    "_GameplayEnterSoundSystem__playExitSound", 
    "_GameplayEnterSoundSystem__playPrebattleVo", 
    "_GameplayEnterSoundSystem__sessionProvider", 
    "_PREBATTLE_VO_START_TIME", 
    "onMappingLoaded", 
    "onMappingUnloaded"
  ], 
  "bases": [
    "CGF.System", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### grinch.cgf.register_cgf_systems.GameplayEnterSoundSystem._GameplayEnterSoundSystem__onArenaPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GameplayEnterSoundSystem"
}

**Additional Topics:** Sound and Audio, Battle Logic, Platform and System Integration

### grinch.cgf.register_cgf_systems.GameplayEnterSoundSystem._GameplayEnterSoundSystem__playExitSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GameplayEnterSoundSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### grinch.cgf.register_cgf_systems.GameplayEnterSoundSystem._GameplayEnterSoundSystem__playPrebattleVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GameplayEnterSoundSystem"
}

**Additional Topics:** Sound and Audio, Battle Logic, Platform and System Integration

### grinch.cgf.register_cgf_systems.GameplayEnterSoundSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GameplayEnterSoundSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### grinch.cgf.register_cgf_systems.GameplayEnterSoundSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GameplayEnterSoundSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### grinch.cgf.register_cgf_systems.GiftPickupAndDeliverSoundSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "Activated", 
    "Deactivated", 
    "Reactions", 
    "_GRINCH_GIFT_DELIVERED", 
    "_GRINCH_GIFT_LOST", 
    "_GRINCH_GIFT_PICKUP", 
    "_GRINCH_GIFT_PICKUP_FULL", 
    "_GiftPickupAndDeliverSoundSystem__onVehicleKilled", 
    "_GiftPickupAndDeliverSoundSystem__sessionProvider", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onVehiclePresentsChanged", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### grinch.cgf.register_cgf_systems.GiftPickupAndDeliverSoundSystem._GiftPickupAndDeliverSoundSystem__onVehicleKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GiftPickupAndDeliverSoundSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration, Vehicles

### grinch.cgf.register_cgf_systems.GiftPickupAndDeliverSoundSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GiftPickupAndDeliverSoundSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### grinch.cgf.register_cgf_systems.GiftPickupAndDeliverSoundSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GiftPickupAndDeliverSoundSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### grinch.cgf.register_cgf_systems.GiftPickupAndDeliverSoundSystem.onVehiclePresentsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, oldPresents, newPresents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GiftPickupAndDeliverSoundSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration, Vehicles

### grinch.cgf.register_cgf_systems.GiftPickupAndDeliverSoundSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GiftPickupAndDeliverSoundSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchBaseHealingComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "animator", 
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchBaseHealingSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "AnimatorAccess", 
    "HealingAccess", 
    "HealingActivated", 
    "HealingRemoved", 
    "Reactions", 
    "_onHealthChanged", 
    "_updateVisual", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchBaseHealingSystem._onHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, attackerID, deltaHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchBaseHealingSystem"
}

**Additional Topics:** Damage and Destruction, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchBaseHealingSystem._updateVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, healComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchBaseHealingSystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchBaseHealingSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchBaseHealingSystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchBaseHealingSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchBaseHealingSystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchBaseHealingSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchBaseHealingSystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchCapturableMinimapMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "editorTitle", 
    "onUpdated"
  ], 
  "bases": [
    "grinch.cgf.ui.GrinchMinimapMarker"
  ]
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchCapturableMinimapMarker.onUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchCapturableMinimapMarker"
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_onUpdateRequested", 
    "_sendEvent", 
    "calculateEstTimeLeft", 
    "calculatePercentage", 
    "calculatePointsPerSecond", 
    "capturablePointName", 
    "editorTitle", 
    "maxPoints", 
    "onDestroy", 
    "pointsForInvader", 
    "rollbackPoints", 
    "set_capturablePointOwnerTeam", 
    "set_currentPoints", 
    "set_invadersCount", 
    "set_invadingTeam", 
    "set_isContested", 
    "set_ownershipState", 
    "trigger"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent", 
    "GrinchCapturablePointComponent.GrinchCapturablePointComponentDescr"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent._onUpdateRequested

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent._sendEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent.calculateEstTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent.calculatePercentage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent.calculatePointsPerSecond

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent.set_capturablePointOwnerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent.set_currentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent.set_invadersCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent.set_invadingTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent.set_isContested

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent.set_ownershipState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent.trigger

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchClientCGFSystems

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "components", 
    "desc", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchDartStunMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "grinch.cgf.ui._GrinchMarkerBase"
  ]
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchDartStunnedVehicleStatusEffectSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "Activated", 
    "Reactions", 
    "Removed", 
    "_loadPrefabOnVehicleSlots", 
    "_onComponentAdded", 
    "_onComponentRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.register_cgf_systems.GrinchDartStunnedVehicleStatusEffectSystem._loadPrefabOnVehicleSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleGO, vehicleName, componentUUID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchDartStunnedVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.register_cgf_systems.GrinchDartStunnedVehicleStatusEffectSystem._onComponentAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchDartStunnedVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchDartStunnedVehicleStatusEffectSystem._onComponentRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchDartStunnedVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchDartStunnedVehicleStatusEffectSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchDartStunnedVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.register_cgf_systems.GrinchDeployMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "source"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchDynComponentTrackerSystem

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

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Vehicle Physics and Movement

### grinch.cgf.register_cgf_systems.GrinchDynComponentTrackerSystem._onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchDynComponentTrackerSystem"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Vehicle Physics and Movement

### grinch.cgf.register_cgf_systems.GrinchDynComponentTrackerSystem.commonUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchDynComponentTrackerSystem"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Vehicle Physics and Movement

### grinch.cgf.register_cgf_systems.GrinchDynComponentTrackerSystem.periodUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchDynComponentTrackerSystem"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Vehicle Physics and Movement

### grinch.cgf.register_cgf_systems.GrinchFrozenEffectSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "Activated", 
    "Reactions", 
    "Removed", 
    "_onComponentAdded", 
    "_onComponentRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Visual Effects, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchFrozenEffectSystem._onComponentAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirableGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchFrozenEffectSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchFrozenEffectSystem._onComponentRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirableGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchFrozenEffectSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchFrozenEffectSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchFrozenEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchHomebaseMarker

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

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchHudCapturablePointSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CapturablePointActivated", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchHudCapturablePointSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchHudCapturablePointSystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem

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

### grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem._hideStatusEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem._isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle, playerAvatar)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem._onMissileActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirableGO, playerAvatar)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem._onMissileRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirableGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem._onVehicleKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, victimID, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem._resetIncomingMissiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.register_cgf_systems.GrinchHudDeployMarkerSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "DeployMarkerActivated", 
    "DeployMarkerIterate", 
    "DeployMarkerRemoved", 
    "Reactions", 
    "_GrinchHudDeployMarkerSystem__sendDeployTimeLeft", 
    "commonUpdate", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchHudDeployMarkerSystem._GrinchHudDeployMarkerSystem__sendDeployTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleID, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchHudDeployMarkerSystem"
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchHudDeployMarkerSystem.commonUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchHudDeployMarkerSystem"
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchHudDeployMarkerSystem.periodUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchHudDeployMarkerSystem"
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchHudGrinchHealingInterruptedStatusEffectSystem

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

### grinch.cgf.register_cgf_systems.GrinchHudGrinchHealingInterruptedStatusEffectSystem._updateHealingInterrupt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchHudGrinchHealingInterruptedStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchHudGrinchHealingInterruptedStatusEffectSystem.commonUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchHudGrinchHealingInterruptedStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchHudGrinchHealingInterruptedStatusEffectSystem.periodUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchHudGrinchHealingInterruptedStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchHudHomebaseMarkerSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "HomebaseAccess", 
    "HomebaseMarkerActivated", 
    "Reactions", 
    "_GrinchHudHomebaseMarkerSystem__onAddedHomebaseMarker", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchHudHomebaseMarkerSystem._GrinchHudHomebaseMarkerSystem__onAddedHomebaseMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, transform)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchHudHomebaseMarkerSystem"
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchHudHomebaseMarkerSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchHudHomebaseMarkerSystem"
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchHudMarkerSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "DartStunMarkerActivated", 
    "DartStunMarkerRemoved", 
    "Reactions", 
    "SonarMarkerActivated", 
    "SonarMarkerRemoved", 
    "_checkAndHide", 
    "_checkAndShow", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchHudMarkerSystem._checkAndHide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, abilityEvtID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchHudMarkerSystem"
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchHudMarkerSystem._checkAndShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, marker, abilityEvtID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchHudMarkerSystem"
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchHudMarkerSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchHudMarkerSystem"
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchHudMinimapSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CapturableMarkerActivated", 
    "CapturableMarkerDeactivated", 
    "CapturableMarkerRemoved", 
    "MarkerActivated", 
    "MarkerDeactivated", 
    "MarkerRemoved", 
    "Reactions", 
    "_GrinchHudMinimapSystem__detachCapturableMarker", 
    "_GrinchHudMinimapSystem__guiSessionProvider", 
    "addMinimapMarker", 
    "removeMinimapMarker", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchHudMinimapSystem._GrinchHudMinimapSystem__detachCapturableMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchHudMinimapSystem"
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchHudMinimapSystem.addMinimapMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, transform)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchHudMinimapSystem"
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchHudMinimapSystem.removeMinimapMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchHudMinimapSystem"
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchHudMinimapSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchHudMinimapSystem"
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchHudRageUndeadMarkerSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "Reactions", 
    "UndeadMarkerActivated", 
    "UndeadMarkerRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchHudRageUndeadMarkerSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchHudRageUndeadMarkerSystem"
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchMinimapMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "areaRadius", 
    "category", 
    "container", 
    "disappearanceRadius", 
    "domain", 
    "editorTitle", 
    "offset", 
    "onlyTranslation", 
    "reverseDisappearing", 
    "symbol", 
    "type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchMusicSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "Reactions", 
    "_COUNT_DOWN_DURATION", 
    "_GIFT_SPAWN_EVENT_TIMES", 
    "_GrinchMusicSystem__getUniqueCallbackID", 
    "_GrinchMusicSystem__onArenaPeriodChange", 
    "_GrinchMusicSystem__removeCallbacks", 
    "_GrinchMusicSystem__resetCallbacks", 
    "_GrinchMusicSystem__sessionProvider", 
    "_GrinchMusicSystem__triggerMusicEvent", 
    "_MUSIC_BATTLE_END", 
    "_MUSIC_BATTLE_START", 
    "_MUSIC_RECONNECTED", 
    "onMappingLoaded", 
    "onMappingUnloaded"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchMusicSystem._GrinchMusicSystem__getUniqueCallbackID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchMusicSystem"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Events and Handlers, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchMusicSystem._GrinchMusicSystem__onArenaPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchMusicSystem"
}

**Additional Topics:** Sound and Audio, Battle Logic, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchMusicSystem._GrinchMusicSystem__removeCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchMusicSystem"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Events and Handlers, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchMusicSystem._GrinchMusicSystem__resetCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchMusicSystem"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Events and Handlers, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchMusicSystem._GrinchMusicSystem__triggerMusicEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchMusicSystem"
}

**Additional Topics:** Sound and Audio, Events and Handlers, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchMusicSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchMusicSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchMusicSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchMusicSystem"
}

**Additional Topics:** Sound and Audio, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchRageSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "Activated", 
    "Reactions", 
    "Removed", 
    "_onComponentAdded", 
    "_onComponentRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchRageSystem._onComponentAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirableGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchRageSystem"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchRageSystem._onComponentRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirableGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchRageSystem"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchRageSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchRageSystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchRageUndeadMarker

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

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchSonarMarkedEffectSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "Activated", 
    "Reactions", 
    "Removed", 
    "_onComponentAdded", 
    "_onComponentRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Visual Effects, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchSonarMarkedEffectSystem._onComponentAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirableGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchSonarMarkedEffectSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchSonarMarkedEffectSystem._onComponentRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchSonarMarkedEffectSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchSonarMarkedEffectSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchSonarMarkedEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchSonarMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "grinch.cgf.ui._GrinchMarkerBase"
  ]
}

**Additional Topics:** Battle Interface and HUD, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchSonarRevealEffectSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "Activated", 
    "Reactions", 
    "Removed", 
    "_onComponentAdded", 
    "_onComponentRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Visual Effects, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchSonarRevealEffectSystem._onComponentAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirableGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchSonarRevealEffectSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchSonarRevealEffectSystem._onComponentRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirableGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchSonarRevealEffectSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchSonarRevealEffectSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchSonarRevealEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchStealthSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "Activated", 
    "Reactions", 
    "Removed", 
    "_onComponentAdded", 
    "_onComponentRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchStealthSystem._onComponentAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirableGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchStealthSystem"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchStealthSystem._onComponentRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirableGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchStealthSystem"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchStealthSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchStealthSystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchUndeadSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "Activated", 
    "Reactions", 
    "Removed", 
    "_onComponentAdded", 
    "_onComponentRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchUndeadSystem._onComponentAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirableGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchUndeadSystem"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchUndeadSystem._onComponentRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirableGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchUndeadSystem"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchUndeadSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchUndeadSystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchVehicleStatusEffectSystem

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

### grinch.cgf.register_cgf_systems.GrinchVehicleStatusEffectSystem._checkAndShowStatusEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirable, playerAvatar)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.register_cgf_systems.GrinchVehicleStatusEffectSystem._onRemoveComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirable, playerAvatar)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.GrinchVehicleStatusEffectSystem._setupAndShowStatusEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleGO, expirable, playerAvatar)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.register_cgf_systems.GrinchVehicleStatusEffectSystem._showStatusEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirable, status, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.register_cgf_systems.GrinchVehicleStatusEffectSystem.commonUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.register_cgf_systems.GrinchVehicleStatusEffectSystem.periodUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.GrinchVehicleStatusEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration, Vehicles

### grinch.cgf.register_cgf_systems.LanguageSwitchSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "Reactions", 
    "_NAME", 
    "_VALUE_CN", 
    "_VALUE_NON_RU", 
    "_getValue", 
    "getLanguageSwitch", 
    "getSwitchGroupName", 
    "onMappingLoaded"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Localization and Text, Platform and System Integration

### grinch.cgf.register_cgf_systems.LanguageSwitchSystem._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.LanguageSwitchSystem"
}

**Additional Topics:** Localization and Text, Platform and System Integration

### grinch.cgf.register_cgf_systems.LanguageSwitchSystem.getLanguageSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.LanguageSwitchSystem"
}

**Additional Topics:** Localization and Text, Platform and System Integration

### grinch.cgf.register_cgf_systems.LanguageSwitchSystem.getSwitchGroupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.LanguageSwitchSystem"
}

**Additional Topics:** Localization and Text, Platform and System Integration

### grinch.cgf.register_cgf_systems.LanguageSwitchSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.LanguageSwitchSystem"
}

**Additional Topics:** Localization and Text, Platform and System Integration

### grinch.cgf.register_cgf_systems.MissileLauncherSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "Created", 
    "LauncherAccess", 
    "Reactions", 
    "Removed", 
    "_UPDATE_PERIOD", 
    "_getMissileLauncherCache", 
    "_onStateChanged", 
    "_processVehicleGOs", 
    "_removeFromMap", 
    "_unsubscribe", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.MissileLauncherSystem._getMissileLauncherCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.MissileLauncherSystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.MissileLauncherSystem._onStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.MissileLauncherSystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.MissileLauncherSystem._processVehicleGOs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.MissileLauncherSystem"
}

**Additional Topics:** Platform and System Integration, Vehicles

### grinch.cgf.register_cgf_systems.MissileLauncherSystem._removeFromMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.MissileLauncherSystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.MissileLauncherSystem._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.MissileLauncherSystem"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### grinch.cgf.register_cgf_systems.MissileLauncherSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.MissileLauncherSystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.PresentCarrySystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "EntitySyncAccess", 
    "PresentActivated", 
    "PresentIterate", 
    "Reactions", 
    "StackActivated", 
    "TransformAccess", 
    "_PresentCarrySystem__getVehicle", 
    "_PresentCarrySystem__setPresentType", 
    "setCounter", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.PresentCarrySystem._PresentCarrySystem__getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.PresentCarrySystem"
}

**Additional Topics:** Platform and System Integration, Vehicles

### grinch.cgf.register_cgf_systems.PresentCarrySystem._PresentCarrySystem__setPresentType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, present, isBig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.PresentCarrySystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.PresentCarrySystem.setCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, presents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.PresentCarrySystem"
}

**Additional Topics:** Statistics and Analytics, Platform and System Integration

### grinch.cgf.register_cgf_systems.PresentCarrySystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.PresentCarrySystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.PresentComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "bigPresent", 
    "category", 
    "editorTitle", 
    "getVehicle", 
    "present", 
    "rotationTarget", 
    "setVehicle", 
    "top", 
    "topY", 
    "topYBig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.PresentComponent.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.PresentComponent"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Vehicles

### grinch.cgf.register_cgf_systems.PresentComponent.setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.PresentComponent"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Vehicles

### grinch.cgf.register_cgf_systems.PresentStackComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "appearance", 
    "category", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.RocketAccelerationAbilityStateListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "end", 
    "endDuration", 
    "idle", 
    "soundActiveNPC", 
    "soundActivePC", 
    "soundDisable", 
    "soundEmpty", 
    "soundReady", 
    "soundStopNPC", 
    "soundStopPC", 
    "sound_l", 
    "sound_r", 
    "start", 
    "startDuration", 
    "vseComponent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicle Physics and Movement

### grinch.cgf.register_cgf_systems.SnowstormHintSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "Activated", 
    "Deactivated", 
    "Reactions", 
    "TriggerAccess", 
    "_SnowstormHintSystem__guiSessionProvider", 
    "_SnowstormHintSystem__onEnter", 
    "_SnowstormHintSystem__onExit", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.SnowstormHintSystem._SnowstormHintSystem__onEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, snowstormGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.SnowstormHintSystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.SnowstormHintSystem._SnowstormHintSystem__onExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, snowstormGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.SnowstormHintSystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.SnowstormHintSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.SnowstormHintSystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.SoundComponentSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "NotificationCreated", 
    "NotificationRemoved", 
    "Reactions", 
    "Sound2DCreated", 
    "Sound2DRemoved", 
    "Sound3DCreated", 
    "Sound3DRemoved", 
    "VehicleSoundCreated", 
    "VehicleSoundRemoved", 
    "_SoundComponentSystem__TIME_BEETWEN_UNIQUE_EVENT", 
    "_SoundComponentSystem__checkAvatarCondition", 
    "_SoundComponentSystem__checkConditions", 
    "_SoundComponentSystem__onEnterVehicleSound", 
    "_SoundComponentSystem__onExitVehicleSound", 
    "_SoundComponentSystem__onVehicleEnterWorld", 
    "_SoundComponentSystem__play2d", 
    "_SoundComponentSystem__play3d", 
    "_SoundComponentSystem__playNotification", 
    "_SoundComponentSystem__playVehiclePart", 
    "_SoundComponentSystem__playVehicleRoot", 
    "_SoundComponentSystem__registerPendingVehicle", 
    "onMappingUnloaded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.SoundComponentSystem._SoundComponentSystem__checkAvatarCondition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.SoundComponentSystem"
}

**Additional Topics:** Entities and Components, Sound and Audio, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.SoundComponentSystem._SoundComponentSystem__checkConditions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.SoundComponentSystem"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.SoundComponentSystem._SoundComponentSystem__onEnterVehicleSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sound, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.SoundComponentSystem"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.SoundComponentSystem._SoundComponentSystem__onExitVehicleSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.SoundComponentSystem"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.SoundComponentSystem._SoundComponentSystem__onVehicleEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.SoundComponentSystem"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.SoundComponentSystem._SoundComponentSystem__play2d

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundName, conditionsStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.SoundComponentSystem"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.SoundComponentSystem._SoundComponentSystem__play3d

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundName, go, conditionsStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.SoundComponentSystem"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.SoundComponentSystem._SoundComponentSystem__playNotification

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.SoundComponentSystem"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.SoundComponentSystem._SoundComponentSystem__playVehiclePart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, soundName, partIndex, conditionsStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.SoundComponentSystem"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.SoundComponentSystem._SoundComponentSystem__playVehicleRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, soundName, conditionsStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.SoundComponentSystem"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.SoundComponentSystem._SoundComponentSystem__registerPendingVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, cb, arguments)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.SoundComponentSystem"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.SoundComponentSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.SoundComponentSystem"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.SoundComponentSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.SoundComponentSystem"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.SoundNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "conditions", 
    "editorTitle", 
    "isUnique", 
    "onEnterNotification", 
    "onExitNotification", 
    "onlyForPlayerVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Platform and System Integration, Social Features and Communication

### grinch.cgf.register_cgf_systems.VehicleSound

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SOUND_OBJ_NAMES_TO_INDEXES", 
    "editorTitle", 
    "getSoundObjectIndex", 
    "onEnterSoundNPC", 
    "onExitSoundNPC", 
    "soundObjectName"
  ], 
  "bases": [
    "grinch.cgf.sound_components.ConditionalSound3D"
  ]
}

**Additional Topics:** Sound and Audio, Platform and System Integration, Vehicles

### grinch.cgf.register_cgf_systems.VehicleSound.getSoundObjectIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.register_cgf_systems.VehicleSound"
}

**Additional Topics:** Sound and Audio, Platform and System Integration, Vehicles

### grinch.cgf.register_cgf_systems._grinchPredicate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems._presentCarryPredicate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.register_cgf_systems.makeComponentOnParamsPredicate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusCap, disabledPerformanceGroup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.register_cgf_systems.registerModule

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

## Relationships

- grinch.cgf.register_cgf_systems.ExpirableUndead - **INHERITS** -> grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.ConditionalSound2D - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchDynComponentTrackerSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchDynComponentTrackerSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchDynComponentTrackerSystem.periodUpdate (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchDynComponentTrackerSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchDynComponentTrackerSystem.commonUpdate (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchDynComponentTrackerSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchDynComponentTrackerSystem._onUpdate (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchSonarMarker - **INHERITS** -> grinch.cgf.ui._GrinchMarkerBase (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchClientCGFSystems - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.RocketAccelerationAbilityStateListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchHudGrinchHealingInterruptedStatusEffectSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchHudGrinchHealingInterruptedStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchHudGrinchHealingInterruptedStatusEffectSystem.commonUpdate (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchHudGrinchHealingInterruptedStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchHudGrinchHealingInterruptedStatusEffectSystem._updateHealingInterrupt (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchHudGrinchHealingInterruptedStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchHudGrinchHealingInterruptedStatusEffectSystem.periodUpdate (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.LanguageSwitchSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.LanguageSwitchSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.LanguageSwitchSystem.getLanguageSwitch (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.LanguageSwitchSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.LanguageSwitchSystem.getSwitchGroupName (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.LanguageSwitchSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.LanguageSwitchSystem._getValue (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.LanguageSwitchSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.LanguageSwitchSystem.onMappingLoaded (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.PresentStackComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchUndeadSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchUndeadSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchUndeadSystem._onComponentAdded (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchUndeadSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchUndeadSystem._onComponentRemoved (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchUndeadSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchUndeadSystem.update (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchHudMinimapSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchHudMinimapSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchHudMinimapSystem.addMinimapMarker (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchHudMinimapSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchHudMinimapSystem.update (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchHudMinimapSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchHudMinimapSystem._GrinchHudMinimapSystem__detachCapturableMarker (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchHudMinimapSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchHudMinimapSystem.removeMinimapMarker (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.ARENA_BONUS_TYPE_CAPS - **INHERITS** -> arena_bonus_type_caps.ARENA_BONUS_TYPE_CAPS (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.ARENA_BONUS_TYPE_CAPS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.ARENA_BONUS_TYPE_CAPS._const_type (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.ExpirableRage - **INHERITS** -> grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchHomebaseMarker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GameplayEnterSoundSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GameplayEnterSoundSystem - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GameplayEnterSoundSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GameplayEnterSoundSystem.onMappingUnloaded (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GameplayEnterSoundSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GameplayEnterSoundSystem._GameplayEnterSoundSystem__onArenaPeriodChange (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GameplayEnterSoundSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GameplayEnterSoundSystem._GameplayEnterSoundSystem__playPrebattleVo (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GameplayEnterSoundSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GameplayEnterSoundSystem._GameplayEnterSoundSystem__playExitSound (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GameplayEnterSoundSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GameplayEnterSoundSystem.onMappingLoaded (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchRageUndeadMarker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.register_cgf_systems - **IMPORTS** -> CGF (Runtime module namespace reference)
- grinch.cgf.register_cgf_systems.GrinchFrozenEffectSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchFrozenEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchFrozenEffectSystem._onComponentAdded (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchFrozenEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchFrozenEffectSystem._onComponentRemoved (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchFrozenEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchFrozenEffectSystem.update (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchRageSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchRageSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchRageSystem._onComponentAdded (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchRageSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchRageSystem._onComponentRemoved (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchRageSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchRageSystem.update (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchDartStunMarker - **INHERITS** -> grinch.cgf.ui._GrinchMarkerBase (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.ExpirableGrinchSonarMarked - **INHERITS** -> grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchMinimapMarker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem.update (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem._resetIncomingMissiles (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem.onMappingLoaded (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem._hideStatusEffect (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem.onMappingUnloaded (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem._onMissileActivated (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem._isPlayerVehicle (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem._onVehicleKilled (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchHudChasedByMissileVehicleStatusEffectSystem._onMissileRemoved (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchHudMarkerSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchHudMarkerSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchHudMarkerSystem._checkAndHide (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchHudMarkerSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchHudMarkerSystem._checkAndShow (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchHudMarkerSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchHudMarkerSystem.update (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchHudHomebaseMarkerSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchHudHomebaseMarkerSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchHudHomebaseMarkerSystem._GrinchHudHomebaseMarkerSystem__onAddedHomebaseMarker (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchHudHomebaseMarkerSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchHudHomebaseMarkerSystem.update (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.SoundNotification - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchHudRageUndeadMarkerSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchHudRageUndeadMarkerSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchHudRageUndeadMarkerSystem.update (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.ExpirableGrinchGlue - **INHERITS** -> grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.ExpirableGrinchFrost - **INHERITS** -> grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchCapturableMinimapMarker - **INHERITS** -> grinch.cgf.ui.GrinchMinimapMarker (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchCapturableMinimapMarker - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchCapturableMinimapMarker.onUpdated (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchMusicSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchMusicSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchMusicSystem._GrinchMusicSystem__removeCallbacks (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchMusicSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchMusicSystem.onMappingLoaded (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchMusicSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchMusicSystem._GrinchMusicSystem__getUniqueCallbackID (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchMusicSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchMusicSystem._GrinchMusicSystem__onArenaPeriodChange (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchMusicSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchMusicSystem.onMappingUnloaded (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchMusicSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchMusicSystem._GrinchMusicSystem__triggerMusicEvent (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchMusicSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchMusicSystem._GrinchMusicSystem__resetCallbacks (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.PresentComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.PresentComponent - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.PresentComponent.getVehicle (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.PresentComponent - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.PresentComponent.setVehicle (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchDartStunnedVehicleStatusEffectSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchDartStunnedVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchDartStunnedVehicleStatusEffectSystem._onComponentAdded (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchDartStunnedVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchDartStunnedVehicleStatusEffectSystem._loadPrefabOnVehicleSlots (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchDartStunnedVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchDartStunnedVehicleStatusEffectSystem.update (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchDartStunnedVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchDartStunnedVehicleStatusEffectSystem._onComponentRemoved (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.ExpirableGrinchSonarRevealed - **INHERITS** -> grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchBaseHealingComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchHudCapturablePointSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchHudCapturablePointSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchHudCapturablePointSystem.update (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.ExpirableHealingInterrupted - **INHERITS** -> grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.SnowstormHintSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.SnowstormHintSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.SnowstormHintSystem._SnowstormHintSystem__onExit (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.SnowstormHintSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.SnowstormHintSystem.update (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.SnowstormHintSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.SnowstormHintSystem._SnowstormHintSystem__onEnter (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GiftPickupAndDeliverSoundSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GiftPickupAndDeliverSoundSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GiftPickupAndDeliverSoundSystem._GiftPickupAndDeliverSoundSystem__onVehicleKilled (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GiftPickupAndDeliverSoundSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GiftPickupAndDeliverSoundSystem.onVehiclePresentsChanged (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GiftPickupAndDeliverSoundSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GiftPickupAndDeliverSoundSystem.onMappingUnloaded (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GiftPickupAndDeliverSoundSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GiftPickupAndDeliverSoundSystem.update (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GiftPickupAndDeliverSoundSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GiftPickupAndDeliverSoundSystem.onMappingLoaded (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent - **INHERITS** -> GrinchCapturablePointComponent.GrinchCapturablePointComponentDescr (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent.set_invadersCount (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent.set_currentPoints (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent._onUpdateRequested (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent.calculatePointsPerSecond (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent.set_ownershipState (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent._sendEvent (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent.set_isContested (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent.onDestroy (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent.trigger (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent.set_invadingTeam (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent.set_capturablePointOwnerTeam (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent.calculatePercentage (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchCapturablePointComponent.calculateEstTimeLeft (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchSonarMarkedEffectSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchSonarMarkedEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchSonarMarkedEffectSystem._onComponentAdded (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchSonarMarkedEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchSonarMarkedEffectSystem._onComponentRemoved (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchSonarMarkedEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchSonarMarkedEffectSystem.update (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchBaseHealingSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchBaseHealingSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchBaseHealingSystem.onMappingUnloaded (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchBaseHealingSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchBaseHealingSystem.update (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchBaseHealingSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchBaseHealingSystem.onMappingLoaded (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchBaseHealingSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchBaseHealingSystem._updateVisual (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchBaseHealingSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchBaseHealingSystem._onHealthChanged (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchDeployMarker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchStealthSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchStealthSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchStealthSystem._onComponentAdded (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchStealthSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchStealthSystem._onComponentRemoved (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchStealthSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchStealthSystem.update (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.ExpirableStealth - **INHERITS** -> grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.PresentCarrySystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.PresentCarrySystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.PresentCarrySystem._PresentCarrySystem__getVehicle (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.PresentCarrySystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.PresentCarrySystem.setCounter (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.PresentCarrySystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.PresentCarrySystem.update (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.PresentCarrySystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.PresentCarrySystem._PresentCarrySystem__setPresentType (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.ConditionalSound3D - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchHudDeployMarkerSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchHudDeployMarkerSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchHudDeployMarkerSystem.commonUpdate (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchHudDeployMarkerSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchHudDeployMarkerSystem.periodUpdate (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchHudDeployMarkerSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchHudDeployMarkerSystem._GrinchHudDeployMarkerSystem__sendDeployTimeLeft (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.ExpirableChasedByMissile - **INHERITS** -> grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.SoundComponentSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.SoundComponentSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.SoundComponentSystem._SoundComponentSystem__playVehicleRoot (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.SoundComponentSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.SoundComponentSystem._SoundComponentSystem__registerPendingVehicle (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.SoundComponentSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.SoundComponentSystem._SoundComponentSystem__onEnterVehicleSound (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.SoundComponentSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.SoundComponentSystem.update (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.SoundComponentSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.SoundComponentSystem._SoundComponentSystem__playVehiclePart (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.SoundComponentSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.SoundComponentSystem._SoundComponentSystem__playNotification (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.SoundComponentSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.SoundComponentSystem._SoundComponentSystem__checkAvatarCondition (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.SoundComponentSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.SoundComponentSystem._SoundComponentSystem__onExitVehicleSound (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.SoundComponentSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.SoundComponentSystem._SoundComponentSystem__play3d (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.SoundComponentSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.SoundComponentSystem.onMappingUnloaded (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.SoundComponentSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.SoundComponentSystem._SoundComponentSystem__play2d (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.SoundComponentSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.SoundComponentSystem._SoundComponentSystem__checkConditions (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.SoundComponentSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.SoundComponentSystem._SoundComponentSystem__onVehicleEnterWorld (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.MissileLauncherSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.MissileLauncherSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.MissileLauncherSystem._unsubscribe (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.MissileLauncherSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.MissileLauncherSystem._getMissileLauncherCache (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.MissileLauncherSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.MissileLauncherSystem.update (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.MissileLauncherSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.MissileLauncherSystem._onStateChanged (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.MissileLauncherSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.MissileLauncherSystem._processVehicleGOs (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.MissileLauncherSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.MissileLauncherSystem._removeFromMap (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.VehicleSound - **INHERITS** -> grinch.cgf.sound_components.ConditionalSound3D (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.VehicleSound - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.VehicleSound.getSoundObjectIndex (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchVehicleStatusEffectSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchVehicleStatusEffectSystem.commonUpdate (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchVehicleStatusEffectSystem.periodUpdate (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchVehicleStatusEffectSystem._showStatusEffect (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchVehicleStatusEffectSystem._onRemoveComponent (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchVehicleStatusEffectSystem._setupAndShowStatusEffect (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchVehicleStatusEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchVehicleStatusEffectSystem._checkAndShowStatusEffect (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchSonarRevealEffectSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.register_cgf_systems.GrinchSonarRevealEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchSonarRevealEffectSystem._onComponentAdded (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchSonarRevealEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchSonarRevealEffectSystem._onComponentRemoved (Runtime class dictionary)
- grinch.cgf.register_cgf_systems.GrinchSonarRevealEffectSystem - **DECLARES_METHOD** -> grinch.cgf.register_cgf_systems.GrinchSonarRevealEffectSystem.update (Runtime class dictionary)