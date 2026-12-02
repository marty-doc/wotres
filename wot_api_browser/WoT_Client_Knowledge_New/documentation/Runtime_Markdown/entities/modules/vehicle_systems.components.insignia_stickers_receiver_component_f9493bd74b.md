# vehicle_systems.components.insignia_stickers_receiver_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/vehicle_systems.components.insignia_stickers_receiver_component
- **Objects:** 57
- **Updated:** 2026-12-02 11:23:20

## Objects

### vehicle_systems.components.insignia_stickers_receiver_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicle_systems/components/insignia_stickers_receiver_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "GenericComponents", 
    "GpuDecals", 
    "IHangarSpace", 
    "IS_EDITOR", 
    "Insignia", 
    "InsigniaStickersReceiverComponent", 
    "InsigniaStickersReceiverSystem", 
    "Math", 
    "VehicleSlots", 
    "absolute_import", 
    "dependency", 
    "findParentVehicleAppearance", 
    "isPlayerAccount", 
    "registerComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.insignia_stickers_receiver_component.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.insignia_stickers_receiver_component.Insignia

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "Indexes", 
    "NodeNames", 
    "Types"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.insignia_stickers_receiver_component.Insignia.Indexes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.Insignia"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.insignia_stickers_receiver_component.Insignia.NodeNames

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.Insignia"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.insignia_stickers_receiver_component.Insignia.Types

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.Insignia"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverComponent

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

### vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem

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

### vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem.attach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameobject, vehicleStickersReceiver, gpuDecalsReceiver, dynamicModelComponent, transformComponent, transformAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem.onDecalsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem.vehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.insignia_stickers_receiver_component.VehicleSlots

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CHASSIS", 
    "GUN", 
    "GUN_COLLISION", 
    "GUN_FIRE", 
    "GUN_INCLINATION", 
    "GUN_JOINT", 
    "GUN_RECOIL", 
    "GUN_RECOIL_L", 
    "GUN_RECOIL_R", 
    "HULL", 
    "TURRET", 
    "TURRET_COLLISION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.insignia_stickers_receiver_component.VehicleSlots._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.VehicleSlots"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.insignia_stickers_receiver_component.findParentVehicleAppearance

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gameObject)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Vehicle Customization, Equipment and Consumables, User Interface

### vehicle_systems.components.insignia_stickers_receiver_component.isPlayerAccount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.insignia_stickers_receiver_component.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

## Relationships

- vehicle_systems.components.insignia_stickers_receiver_component.Insignia - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.insignia_stickers_receiver_component.Insignia - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.Insignia.NodeNames (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.Insignia - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.Insignia.Types (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.Insignia - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.Insignia.Indexes (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component - **IMPORTS** -> GpuDecals (Runtime module namespace reference)
- vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.insignia_stickers_receiver_component - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty - **DECLARES_PROPERTY** -> vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty.index (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty - **DECLARES_PROPERTY** -> vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty.name (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty.applyIndex (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty - **DECLARES_PROPERTY** -> vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty.ownerName (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty - **DECLARES_PROPERTY** -> vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty.metadata (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.VehicleSlots - **INHERITS** -> enum.Enum (Runtime class __bases__)
- vehicle_systems.components.insignia_stickers_receiver_component.VehicleSlots - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.VehicleSlots._member_type_ (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem.onMappingUnloaded (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem.onDecalsUpdated (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem.update (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem.attach (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem.vehicleChanged (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem.onMappingLoaded (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.getAnchorParams (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_PROPERTY** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.isModelLoaded (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.removeVehicle (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_PROPERTY** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.visibilityMask (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_PROPERTY** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.space (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.init (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.refreshSpace (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.destroy (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_PROPERTY** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.isPremium (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_PROPERTY** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_PROPERTY** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.spaceInited (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_PROPERTY** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_PROPERTY** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.spaceID (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_PROPERTY** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.spacePath (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.spaceLoading (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_PROPERTY** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.inited (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_PROPERTY** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.videoCameraController (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.updateVehicle (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- vehicle_systems.components.insignia_stickers_receiver_component - **IMPORTS** -> CGF (Runtime module namespace reference)
- vehicle_systems.components.insignia_stickers_receiver_component - **IMPORTS** -> Math (Runtime module namespace reference)