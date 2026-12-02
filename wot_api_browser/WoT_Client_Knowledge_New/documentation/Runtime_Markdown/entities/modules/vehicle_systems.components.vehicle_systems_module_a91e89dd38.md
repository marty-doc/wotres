# vehicle_systems.components.vehicle_systems_module

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/vehicle_systems.components.vehicle_systems_module
- **Objects:** 60
- **Updated:** 2026-12-02 11:23:21

## Objects

### vehicle_systems.components.vehicle_systems_module

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicle_systems/components/vehicle_systems_module.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "CGF", 
    "ClientWorld", 
    "DamageStickerComponent", 
    "DamageStickerSystem", 
    "DebrisCrashedTrackComponent", 
    "DebrisCrashedTrackSystem", 
    "DecalComponentSystem", 
    "GenericComponents", 
    "HangarVehicleStateSwitcherSystem", 
    "InsigniaStickersReceiverComponent", 
    "InsigniaStickersReceiverSystem", 
    "VehicleAssemblySystem", 
    "VehicleCustomEffectsSettings", 
    "VehicleCustomEffectsSystem", 
    "VehiclePickupSystem", 
    "VehicleSystemsModule", 
    "absolute_import", 
    "clientWorldsPredicate", 
    "registerModule"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_systems_module.ClientWorld

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "AllWorlds", 
    "BATTLE", 
    "EDITOR", 
    "HANGAR", 
    "NONE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_systems_module.ClientWorld._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.ClientWorld"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### vehicle_systems.components.vehicle_systems_module.DamageStickerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "category", 
    "damageSticker", 
    "domain", 
    "editorTitle", 
    "fadeoutTime", 
    "lodDistance", 
    "offset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_systems_module.DamageStickerSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "Reactions", 
    "StickerActivated", 
    "StickerDeaactivated", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_systems_module.DamageStickerSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DamageStickerSystem"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "CURRENT_DEBRIS_COUNT", 
    "MAX_DEBRIS_COUNT", 
    "boundEffects", 
    "createDebrisGameObject", 
    "debrisDesc", 
    "debrisGameObject", 
    "domain", 
    "hitPoint", 
    "isLeft", 
    "isPlayer", 
    "modelsSet", 
    "pairIndex", 
    "removeDebrisGameObject", 
    "shouldCreateDebris", 
    "trackPairDesc", 
    "userVisible", 
    "vehicleDescriptor", 
    "vehicleFilter", 
    "vseVisible", 
    "wheelsGameObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.boundEffects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.createDebrisGameObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.debrisDesc

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.debrisGameObject

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.hitPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.isLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.isPlayer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.modelsSet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.pairIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.removeDebrisGameObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.shouldCreateDebris

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.trackPairDesc

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.vehicleDescriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.vehicleFilter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.wheelsGameObject

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "Activated", 
    "AuditionAccess", 
    "CompositeTrackAccess", 
    "CrashedTracksControllerAccess", 
    "DEBRIS_MAX_LIFETIME", 
    "Deactivated", 
    "EffectActivated", 
    "EffectDeactivated", 
    "NodeAccess", 
    "PickupActivated", 
    "PickupDeactivated", 
    "RTPC_OUTER_TRACK_STATE", 
    "Reactions", 
    "SuspensionAccess", 
    "TrackAccess", 
    "TrackDebrisAccess", 
    "WheelsAccess", 
    "_DebrisCrashedTrackSystem__adjustTrackAudition", 
    "_DebrisCrashedTrackSystem__createDebris", 
    "_DebrisCrashedTrackSystem__forEachValidTrackGameObject", 
    "_DebrisCrashedTrackSystem__generateDestructionEffect", 
    "_DebrisCrashedTrackSystem__recreatePhysicalDestroyedTrack", 
    "_DebrisCrashedTrackSystem__recreatePhysicalDestroyedTracks", 
    "_DebrisCrashedTrackSystem__remapNodes", 
    "_DebrisCrashedTrackSystem__removePhysicalDestroyedTrack", 
    "_DebrisCrashedTrackSystem__removePhysicalDestroyedTracks", 
    "_DebrisCrashedTrackSystem__switchVehicleTrackVisibility", 
    "_DebrisCrashedTrackSystem__unmapNodes", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__adjustTrackAudition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amountOfBrokenTracks, appearanceGo, auditionAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__createDebris

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, track, debrisComponent, queue, tracksAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__forEachValidTrackGameObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appearance, predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__generateDestructionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, debris)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, User Interface

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__recreatePhysicalDestroyedTrack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queue, compositeTrackAccess, debrisTrackAccess, tracksAccess, trackGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__recreatePhysicalDestroyedTracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appearance, queue, compositeTrackAccess, debrisTrackAccess, tracksAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__remapNodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, debris, queue, remapperAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__removePhysicalDestroyedTrack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, debrisTrackAccess, trackGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__removePhysicalDestroyedTracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appearance, debrisTrackAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__switchVehicleTrackVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, track, debris, isVisible, wheelsAccess, tracksAccess, compositeTrackAccess, debrisTrackAccess, suspensionAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__unmapNodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, debris, queue, remapperAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_systems_module.DecalComponentSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DecalActivated", 
    "DecalComponentAccess", 
    "DecalReceiverActivated", 
    "DecalReceiverDeactivated", 
    "DecalReceiverWithSlotActivated", 
    "Reactions", 
    "ReceiverAccess", 
    "_DecalComponentSystem__bindReceiver", 
    "_DecalComponentSystem__isReceiverBinded", 
    "_DecalComponentSystem__unbindReceiver", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_systems_module.DecalComponentSystem._DecalComponentSystem__bindReceiver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (decal, receiver, receiverAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DecalComponentSystem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_systems_module.DecalComponentSystem._DecalComponentSystem__isReceiverBinded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (decal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DecalComponentSystem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_systems_module.DecalComponentSystem._DecalComponentSystem__unbindReceiver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (decal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DecalComponentSystem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_systems_module.DecalComponentSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.DecalComponentSystem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_systems_module.HangarVehicleStateSwitcherSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "Reactions", 
    "SwitcherActivated", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_systems_module.HangarVehicleStateSwitcherSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.HangarVehicleStateSwitcherSystem"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "vehiclePart"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "InsigniaAcitvated", 
    "InsigniaIterate", 
    "Reactions", 
    "TransformAccess", 
    "attach", 
    "hangarSpace", 
    "onDecalsUpdated", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "update", 
    "vehicleChanged"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem.attach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameobject, vehicleStickersReceiver, gpuDecalsReceiver, dynamicModelComponent, transformComponent, transformAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem.onDecalsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem.vehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.vehicle_systems_module.VehicleAssemblySystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "MarkerActivated", 
    "Reactions", 
    "_assemblerReactions", 
    "_assemblers", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_systems_module.VehicleAssemblySystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.VehicleAssemblySystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_systems_module.VehicleCustomEffectsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "additionalEngineSoundNPC", 
    "additionalEngineSoundPC", 
    "category", 
    "disableDefaultChassis", 
    "disableDefaultHull", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_systems_module.VehicleCustomEffectsSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AuditionAccess", 
    "CustomEffectManagerAccess", 
    "Reactions", 
    "VehicleCustomEffectsSettings", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_systems_module.VehicleCustomEffectsSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.VehicleCustomEffectsSystem"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_systems_module.VehiclePickupSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "PickupActivated", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_systems_module.VehiclePickupSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_systems_module.VehiclePickupSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_systems_module.VehicleSystemsModule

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_systems_module.clientWorldsPredicate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (clientWorlds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_systems_module.registerModule

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

## Relationships

- vehicle_systems.components.vehicle_systems_module.VehiclePickupSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- vehicle_systems.components.vehicle_systems_module.VehiclePickupSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.VehiclePickupSystem.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__removePhysicalDestroyedTracks (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__recreatePhysicalDestroyedTrack (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__createDebris (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__adjustTrackAudition (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__generateDestructionEffect (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__switchVehicleTrackVisibility (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__forEachValidTrackGameObject (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__unmapNodes (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__recreatePhysicalDestroyedTracks (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__removePhysicalDestroyedTrack (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__remapNodes (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.VehicleCustomEffectsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_systems_module.HangarVehicleStateSwitcherSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- vehicle_systems.components.vehicle_systems_module.HangarVehicleStateSwitcherSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.HangarVehicleStateSwitcherSystem.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.VehicleSystemsModule - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_systems_module.VehicleCustomEffectsSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- vehicle_systems.components.vehicle_systems_module.VehicleCustomEffectsSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.VehicleCustomEffectsSystem.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.isPlayer (Runtime property descriptor)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.debrisDesc (Runtime property descriptor)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.boundEffects (Runtime property descriptor)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.vehicleFilter (Runtime property descriptor)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.shouldCreateDebris (Runtime property descriptor)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.modelsSet (Runtime property descriptor)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.trackPairDesc (Runtime property descriptor)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.hitPoint (Runtime property descriptor)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.pairIndex (Runtime property descriptor)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.createDebrisGameObject (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.debrisGameObject (Runtime property descriptor)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.removeDebrisGameObject (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.isLeft (Runtime property descriptor)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.vehicleDescriptor (Runtime property descriptor)
- vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_systems_module.DebrisCrashedTrackComponent.wheelsGameObject (Runtime property descriptor)
- vehicle_systems.components.vehicle_systems_module.DamageStickerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_systems_module.ClientWorld - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- vehicle_systems.components.vehicle_systems_module.ClientWorld - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.ClientWorld._member_type_ (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DamageStickerSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- vehicle_systems.components.vehicle_systems_module.DamageStickerSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.DamageStickerSystem.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- vehicle_systems.components.vehicle_systems_module - **IMPORTS** -> CGF (Runtime module namespace reference)
- vehicle_systems.components.vehicle_systems_module.VehicleAssemblySystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- vehicle_systems.components.vehicle_systems_module.VehicleAssemblySystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.VehicleAssemblySystem.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem.onMappingUnloaded (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem.onDecalsUpdated (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem.attach (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem.vehicleChanged (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.InsigniaStickersReceiverSystem.onMappingLoaded (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DecalComponentSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- vehicle_systems.components.vehicle_systems_module.DecalComponentSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.DecalComponentSystem._DecalComponentSystem__unbindReceiver (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DecalComponentSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.DecalComponentSystem.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DecalComponentSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.DecalComponentSystem._DecalComponentSystem__bindReceiver (Runtime class dictionary)
- vehicle_systems.components.vehicle_systems_module.DecalComponentSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_systems_module.DecalComponentSystem._DecalComponentSystem__isReceiverBinded (Runtime class dictionary)