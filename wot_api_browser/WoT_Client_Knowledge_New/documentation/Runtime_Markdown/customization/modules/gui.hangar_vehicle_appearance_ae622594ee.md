# gui.hangar_vehicle_appearance

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/gui.hangar_vehicle_appearance
- **Objects:** 350
- **Updated:** 2026-12-02 11:06:01

## Objects

### gui.hangar_vehicle_appearance

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/hangar_vehicle_appearance.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 89, 
  "attribute_names": [
    "ANCHOR_TYPE_TO_SLOT_TYPE_MAP", 
    "ATTACHMENT_TYPE_TO_SLOT", 
    "ActivateContext", 
    "AnchorHelper", 
    "AnchorId", 
    "AnchorLocation", 
    "AnchorParams", 
    "ApplyArea", 
    "Area", 
    "AttachmentType", 
    "BaseCustomizationSlot", 
    "BigWorld", 
    "CACHE_SYNC_REASON", 
    "CGF", 
    "CameraMovementStates", 
    "CameraRelatedEvents", 
    "ColliderTypes", 
    "EASING_TRANSITION_DURATION", 
    "EVENT_BUS_SCOPE", 
    "EmblemSlot", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "GenericComponents", 
    "HangarCameraSystem", 
    "HangarVehicleAppearance", 
    "ICustomizationService", 
    "IGuiItemsFactory", 
    "IItemsCache", 
    "ISettingsCore", 
    "ITurretAndGunAngles", 
    "List", 
    "MARK_ON_GUN_RECORD", 
    "Math", 
    "ModelsSetParams", 
    "PrefabLoader", 
    "PrefabsMapItem", 
    "SLOT_ASPECT_RATIO", 
    "SLOT_TYPES", 
    "SLOT_TYPE_TO_ANCHOR_TYPE_MAP", 
    "SimpleTurretRotator", 
    "TYPE_CHECKING", 
    "TankNodeNames", 
    "TankPartIndexes", 
    "TankPartNames", 
    "VehicleAppearanceComponent", 
    "VehiclePartsTuple", 
    "VehicleShadowManager", 
    "VehicleStickers", 
    "Vehicular", 
    "_CAMERA_CAPSULE_GUN_SCALE", 
    "_CAMERA_CAPSULE_SCALE", 
    "_CAMERA_MIN_DIST_FACTOR", 
    "_HANGAR_TURRET_SHIFT", 
    "_LoadStateNotifier", 
    "_PROJECTION_DECAL_OVERLAPPING_FACTOR", 
    "_SHOULD_CHECK_DECAL_UNDER_GUN", 
    "_logger", 
    "absolute_import", 
    "camouflages", 
    "createVehicleComposition", 
    "dependency", 
    "division", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_eventBus", 
    "g_tankActiveCamouflage", 
    "getExtraSlotMap", 
    "getObjectSlots", 
    "getProgectionDecalAspect", 
    "hangarCFG", 
    "hasTurretRotator", 
    "logging", 
    "makeCallbackWeak", 
    "math", 
    "math_utils", 
    "namedtuple", 
    "nextTick", 
    "partial", 
    "removeComposition", 
    "typing", 
    "viewitems", 
    "viewvalues", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.AnchorHelper

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

AnchorHelper(location, descriptor, turretYaw, partIdx, attachedPartIdx)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "attachedPartIdx", 
    "descriptor", 
    "location", 
    "partIdx", 
    "turretYaw"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Python API and Object Model

### gui.hangar_vehicle_appearance.AnchorHelper._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.AnchorHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.AnchorHelper._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new AnchorHelper object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.AnchorHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.AnchorHelper._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new AnchorHelper object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.AnchorHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.AnchorHelper.attachedPartIdx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.AnchorHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.AnchorHelper.descriptor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.AnchorHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Python API and Object Model

### gui.hangar_vehicle_appearance.AnchorHelper.location

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.AnchorHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.AnchorHelper.partIdx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.AnchorHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.AnchorHelper.turretYaw

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.AnchorHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.hangar_vehicle_appearance.AnchorId

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

AnchorId(slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "areaId", 
    "regionIdx", 
    "slotType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.AnchorId._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.AnchorId"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.AnchorId._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new AnchorId object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.AnchorId"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.AnchorId._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new AnchorId object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.AnchorId"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.AnchorId.areaId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.AnchorId"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.AnchorId.regionIdx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.AnchorId"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.AnchorId.slotType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.AnchorId"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.AnchorLocation

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

AnchorLocation(position, normal, up)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "normal", 
    "position", 
    "up"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.AnchorLocation._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.AnchorLocation"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.AnchorLocation._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new AnchorLocation object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.AnchorLocation"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.AnchorLocation._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new AnchorLocation object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.AnchorLocation"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.AnchorLocation.normal

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.AnchorLocation"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.AnchorLocation.position

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.AnchorLocation"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.AnchorLocation.up

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.AnchorLocation"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.AnchorParams

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

AnchorParams(location, descriptor, id)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "descriptor", 
    "id", 
    "location"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Python API and Object Model

### gui.hangar_vehicle_appearance.AnchorParams._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.AnchorParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.AnchorParams._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new AnchorParams object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.AnchorParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.AnchorParams._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new AnchorParams object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.AnchorParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.AnchorParams.descriptor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.AnchorParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Python API and Object Model

### gui.hangar_vehicle_appearance.AnchorParams.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.AnchorParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.AnchorParams.location

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.AnchorParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.ApplyArea

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 71, 
  "attribute_names": [
    "ALL", 
    "CAMOUFLAGE_REGIONS", 
    "CAMOUFLAGE_REGIONS_VALUE", 
    "CHASSIS", 
    "CHASSIS_1", 
    "CHASSIS_2", 
    "CHASSIS_3", 
    "CHASSIS_PAINT_REGIONS", 
    "CHASSIS_REGIONS", 
    "CHASSIS_REGIONS_VALUE", 
    "DECAL_REGIONS", 
    "DECAL_REGIONS_VALUE", 
    "EMBLEM_REGIONS", 
    "EMBLEM_REGIONS_VALUE", 
    "GUN", 
    "GUN_1", 
    "GUN_2", 
    "GUN_3", 
    "GUN_CAMOUFLAGE_REGIONS", 
    "GUN_DECAL_REGIONS", 
    "GUN_EMBLEM_REGIONS", 
    "GUN_INSCRIPTION_REGIONS", 
    "GUN_INSIGNIA_REGIONS", 
    "GUN_PAINT_REGIONS", 
    "GUN_PERSONAL_NUMBER_REGIONS", 
    "GUN_REGIONS", 
    "GUN_REGIONS_VALUE", 
    "HULL", 
    "HULL_1", 
    "HULL_2", 
    "HULL_3", 
    "HULL_CAMOUFLAGE_REGIONS", 
    "HULL_DECAL_REGIONS", 
    "HULL_EMBLEM_REGIONS", 
    "HULL_INSCRIPTION_REGIONS", 
    "HULL_INSIGNIA_REGIONS", 
    "HULL_PAINT_REGIONS", 
    "HULL_PERSONAL_NUMBER_REGIONS", 
    "HULL_REGIONS", 
    "HULL_REGIONS_VALUE", 
    "INSCRIPTION_REGIONS", 
    "INSCRIPTION_REGIONS_VALUE", 
    "INSIGNIA_REGIONS", 
    "INSIGNIA_REGIONS_VALUE", 
    "MODIFICATION_REGIONS", 
    "NONE", 
    "PAINT_REGIONS", 
    "PAINT_REGIONS_VALUE", 
    "PERSONAL_NUMBER_REGIONS", 
    "PERSONAL_NUMBER_REGIONS_VALUE", 
    "RANGE", 
    "RANGE_REGIONS_VALUE", 
    "TURRET", 
    "TURRET_1", 
    "TURRET_2", 
    "TURRET_3", 
    "TURRET_CAMOUFLAGE_REGIONS", 
    "TURRET_DECAL_REGIONS", 
    "TURRET_EMBLEM_REGIONS", 
    "TURRET_INSCRIPTION_REGIONS", 
    "TURRET_INSIGNIA_REGIONS", 
    "TURRET_PAINT_REGIONS", 
    "TURRET_PERSONAL_NUMBER_REGIONS", 
    "TURRET_REGIONS", 
    "TURRET_REGIONS_VALUE", 
    "USER_PAINT_ALLOWED_REGIONS", 
    "getAppliedCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.ApplyArea.getAppliedCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ApplyArea"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.Area

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "MISC", 
    "TANK_PARTS"
  ], 
  "bases": [
    "vehicle_systems.tankStructure.TankPartIndexes"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.BaseCustomizationSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "anchorDirection", 
    "anchorPosition", 
    "areaId", 
    "descriptor", 
    "regionIdx", 
    "slotId"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.slots.BaseSlot"
  ]
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.BaseCustomizationSlot.anchorDirection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.BaseCustomizationSlot"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.BaseCustomizationSlot.anchorPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.BaseCustomizationSlot"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.BaseCustomizationSlot.areaId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.BaseCustomizationSlot"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.BaseCustomizationSlot.descriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.BaseCustomizationSlot"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Python API and Object Model

### gui.hangar_vehicle_appearance.BaseCustomizationSlot.regionIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.BaseCustomizationSlot"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.BaseCustomizationSlot.slotId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.BaseCustomizationSlot"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.CameraMovementStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FROM_OBJECT", 
    "MOVING_TO_OBJECT", 
    "ON_OBJECT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.ColliderTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DYNAMIC_COLLIDER", 
    "DYNAMIC_FLAG", 
    "HANGAR_FLAG", 
    "HANGAR_PLAYER_VEHICLE_COLLIDER", 
    "HANGAR_VEHICLE_COLLIDER", 
    "PLATOON_VEHICLE_COLLIDER", 
    "PLAYER_FLAG", 
    "PLAYER_VEHICLE_COLLIDER", 
    "TANK_FLAG", 
    "VEHICLE_COLLIDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.EASING_TRANSITION_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.EmblemSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "applyToFabric", 
    "emblemId", 
    "hideIfDamaged", 
    "isMirrored", 
    "isUVProportional", 
    "rayEnd", 
    "rayStart", 
    "rayUp", 
    "size", 
    "slotId"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.slots.BaseSlot"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.EmblemSlot.applyToFabric

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.EmblemSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.EmblemSlot.emblemId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.EmblemSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.EmblemSlot.hideIfDamaged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.EmblemSlot"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.EmblemSlot.isMirrored

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.EmblemSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.EmblemSlot.isUVProportional

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.EmblemSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.EmblemSlot.rayEnd

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.EmblemSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.EmblemSlot.rayStart

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.EmblemSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.EmblemSlot.rayUp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.EmblemSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.EmblemSlot.size

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.EmblemSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.EmblemSlot.slotId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.EmblemSlot"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.HangarCameraSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 62, 
  "attribute_names": [
    "ActiveCameraAccess", 
    "ActiveCameraIterate", 
    "CameraAccess", 
    "CameraActivated", 
    "CameraFlightAccess", 
    "CameraIterate", 
    "DofAccess", 
    "FlyByAccess", 
    "FovAccess", 
    "IdleAccess", 
    "OrbitAccess", 
    "OrbitActivated", 
    "OrbitIterate", 
    "ParallaxAccess", 
    "Reactions", 
    "ShiftAccess", 
    "TransformAccess", 
    "VehicleToCameraAlignmentAccess", 
    "_HangarCameraSystem__activateDOF", 
    "_HangarCameraSystem__calculateDynamicFov", 
    "_HangarCameraSystem__deactivateCameraComponents", 
    "_HangarCameraSystem__handleLobbyViewMouseEvent", 
    "_HangarCameraSystem__interpolateDOF", 
    "_HangarCameraSystem__interpolateFOV", 
    "_HangarCameraSystem__normaliseAngle", 
    "_HangarCameraSystem__onCameraSwitched", 
    "_HangarCameraSystem__onFlybyFinished", 
    "_HangarCameraSystem__onSetFovSetting", 
    "_HangarCameraSystem__setCameraShift", 
    "_HangarCameraSystem__setupCamera", 
    "_HangarCameraSystem__setupFlightParams", 
    "_HangarCameraSystem__startFlight", 
    "_HangarCameraSystem__switchByCameraName", 
    "_hangarSpace", 
    "_settingsCore", 
    "activateCamera", 
    "activateCameraFlyby", 
    "cameraExists", 
    "deactivateCameraFlyby", 
    "enableMovementByMouse", 
    "enablePlatoonMode", 
    "findCameraGameObjectByName", 
    "getCameraFlyBy", 
    "getCurrentCameraName", 
    "isCameraAdded", 
    "isCameraSwitching", 
    "moveCamera", 
    "onCameraAdded", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onOrbitCameraActivated", 
    "resetCameraTarget", 
    "setDOFParams", 
    "setMinDist", 
    "switchByCameraName", 
    "switchToTank", 
    "tick", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__activateDOF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** User Interface, Camera and View, Entities and Components, Equipment and Consumables

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__interpolateDOF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__interpolateFOV

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__normaliseAngle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, angle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__onCameraSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__onFlybyFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__onSetFovSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__setCameraShift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shiftComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__setupCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__setupFlightParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, prevCameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__startFlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevMatrix, targetMatrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__switchByCameraName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem.activateCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem.activateCameraFlyby

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem.cameraExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem.enablePlatoonMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarCameraSystem.findCameraGameObjectByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem.getCameraFlyBy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem.getCurrentCameraName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem.isCameraAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem.isCameraSwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem.moveCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem.onCameraAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem.resetCameraTarget

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem.setDOFParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem.setMinDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem.switchByCameraName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarCameraSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.HangarVehicleAppearance

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 101, 
  "attribute_names": [
    "_HangarVehicleAppearance__ROOT_NODE_NAME", 
    "_HangarVehicleAppearance__applyAttachmentsVisibility", 
    "_HangarVehicleAppearance__applyCustomization", 
    "_HangarVehicleAppearance__applyToAnchorLocation", 
    "_HangarVehicleAppearance__assembleModel", 
    "_HangarVehicleAppearance__clearCustomLogicComponents", 
    "_HangarVehicleAppearance__correctTurretYaw", 
    "_HangarVehicleAppearance__doFinalSetup", 
    "_HangarVehicleAppearance__fireResourcesLoadedEvent", 
    "_HangarVehicleAppearance__getAnchorHelper", 
    "_HangarVehicleAppearance__getAnchorHelperById", 
    "_HangarVehicleAppearance__getAttachedPartIdx", 
    "_HangarVehicleAppearance__getDecalCorners", 
    "_HangarVehicleAppearance__getEmblemAnchorHelper", 
    "_HangarVehicleAppearance__getGunNode", 
    "_HangarVehicleAppearance__getHullCentralPoint", 
    "_HangarVehicleAppearance__getStyleProgressionOutfitData", 
    "_HangarVehicleAppearance__getTurretYawForAnchor", 
    "_HangarVehicleAppearance__handleAttachmentsUpdated", 
    "_HangarVehicleAppearance__handleEntityUpdated", 
    "_HangarVehicleAppearance__initAnchorsHelpers", 
    "_HangarVehicleAppearance__initAnchorsParams", 
    "_HangarVehicleAppearance__onAnimatorsLoaded", 
    "_HangarVehicleAppearance__onAttachmentLoaded", 
    "_HangarVehicleAppearance__onClanDBIDRetrieved", 
    "_HangarVehicleAppearance__onItemsCacheSyncCompleted", 
    "_HangarVehicleAppearance__onResourcesLoaded", 
    "_HangarVehicleAppearance__onSettingsChanged", 
    "_HangarVehicleAppearance__onVehicleChanged", 
    "_HangarVehicleAppearance__reload", 
    "_HangarVehicleAppearance__reloadShadowManagerTarget", 
    "_HangarVehicleAppearance__setGunMatrix", 
    "_HangarVehicleAppearance__setupModel", 
    "_HangarVehicleAppearance__startBuild", 
    "_HangarVehicleAppearance__updateAnchorHelperWithId", 
    "_HangarVehicleAppearance__updateAnchorsParams", 
    "_HangarVehicleAppearance__updateCamouflage", 
    "_HangarVehicleAppearance__updateCustomLogicComponents", 
    "_HangarVehicleAppearance__updateDecals", 
    "_HangarVehicleAppearance__updatePaint", 
    "_HangarVehicleAppearance__updateProjectionDecals", 
    "_HangarVehicleAppearance__updateStyleProgression", 
    "_cameraPartsIdx", 
    "_connectCollider", 
    "_getActiveOutfit", 
    "_getColliderType", 
    "_getGunPitch", 
    "_getThisVehicleDossierInsigniaRank", 
    "_getTurretYaw", 
    "_initDirtComponent", 
    "_recreateLinks", 
    "_reloadColliderType", 
    "_requestClanDBIDForStickers", 
    "_reset", 
    "attachments", 
    "collisions", 
    "compoundModel", 
    "computeFullVehicleLength", 
    "computeVehicleHeight", 
    "computeVehicleLength", 
    "customizationService", 
    "destroy", 
    "fakeShadowDefinedInHullTexture", 
    "fashion", 
    "fashions", 
    "filter", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getGunPitch", 
    "getVehicleCentralPoint", 
    "id", 
    "isCompositionReady", 
    "isDestroyed", 
    "isLoaded", 
    "isReady", 
    "itemsCache", 
    "itemsFactory", 
    "loadState", 
    "modelsSetParams", 
    "onActivate", 
    "outfit", 
    "recreate", 
    "recreateRequired", 
    "refresh", 
    "remove", 
    "rotateGunForAngle", 
    "rotateGunToDefault", 
    "rotateTurretForAnchor", 
    "setCompositionReady", 
    "settingsCore", 
    "slotPrefabs", 
    "turretAndGunAngles", 
    "typeDescriptor", 
    "updateAnchorsParams", 
    "updateAttachments", 
    "updateCustomization", 
    "vehicleState", 
    "vehicleStickers"
  ], 
  "bases": [
    "cgf_client_common.prefab_loader.PrefabLoader"
  ]
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__applyAttachmentsVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Detection and Visibility, Equipment and Consumables

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__applyCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__applyToAnchorLocation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchorLocation, transform)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__assembleModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Battle Modes and Scenarios, Equipment and Consumables

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__clearCustomLogicComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles, Entities and Components

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__correctTurretYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchorHelper, defaultYaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__doFinalSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__fireResourcesLoadedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Resources and Configuration, Vehicles, Equipment and Consumables

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelperById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getAttachedPartIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, normal, tankPartIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getDecalCorners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, direction, up, slotDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getEmblemAnchorHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getGunNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getHullCentralPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getStyleProgressionOutfitData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getTurretYawForAnchor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchorId, defaultYaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__handleAttachmentsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__handleEntityUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, BigWorld Engine, Entities and Components

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsHelpers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__onAnimatorsLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buildInd, outfit, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Animation, Equipment and Consumables

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__onAttachmentLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attachment, objects, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__onClanDBIDRetrieved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, clanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Clans and Team Play, Equipment and Consumables

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__onItemsCacheSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateReason, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Client-Server Communication, Equipment and Consumables

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__onResourcesLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buildInd, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Resources and Configuration, Vehicles, Equipment and Consumables

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vDesc, vState, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__reloadShadowManagerTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__setGunMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMatrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__setupModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buildIdx, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Battle Modes and Scenarios, Equipment and Consumables

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__startBuild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vDesc, vState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorHelperWithId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, anchorId, newAnchorHelper)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankPartsToUpdate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updateCamouflage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updateCustomLogicComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles, Entities and Components

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updateDecals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updatePaint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updateProjectionDecals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updateStyleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._cameraPartsIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Camera and View, Equipment and Consumables

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._connectCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._getActiveOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._getColliderType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._getGunPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._getThisVehicleDossierInsigniaRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._getTurretYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._initDirtComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dirtComponent, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles, Entities and Components

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._recreateLinks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._reloadColliderType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._requestClanDBIDForStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Clans and Team Play, Client-Server Communication

### gui.hangar_vehicle_appearance.HangarVehicleAppearance._reset

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.attachments

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.collisions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.compoundModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Battle Modes and Scenarios, Equipment and Consumables

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.computeFullVehicleLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.computeVehicleHeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.computeVehicleLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Damage and Destruction, Equipment and Consumables

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.fakeShadowDefinedInHullTexture

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.fashion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.fashions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.getGunPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.getVehicleCentralPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.isCompositionReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.isDestroyed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Damage and Destruction, Equipment and Consumables

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.isLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.loadState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.modelsSetParams

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Battle Modes and Scenarios, Equipment and Consumables

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.onActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.outfit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.recreate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.recreateRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newOutfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.refresh

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.rotateGunForAngle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunPitchAngle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.rotateGunToDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.rotateTurretForAnchor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.setCompositionReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ready)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.slotPrefabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.typeDescriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.updateAttachments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevAttachments)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.updateCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.vehicleState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.HangarVehicleAppearance.vehicleStickers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.HangarVehicleAppearance"
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Damage and Destruction, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

### gui.hangar_vehicle_appearance.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.hangar_vehicle_appearance.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.hangar_vehicle_appearance.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Missions and Objectives

### gui.hangar_vehicle_appearance.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.hangar_vehicle_appearance.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Missions and Objectives

### gui.hangar_vehicle_appearance.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.hangar_vehicle_appearance.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.hangar_vehicle_appearance.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Missions and Objectives

### gui.hangar_vehicle_appearance.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage

### gui.hangar_vehicle_appearance.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Progression and Economy

### gui.hangar_vehicle_appearance.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Graphics and Rendering

### gui.hangar_vehicle_appearance.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Graphics and Rendering

### gui.hangar_vehicle_appearance.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Vehicles

### gui.hangar_vehicle_appearance.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_vehicle_appearance.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_vehicle_appearance.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_vehicle_appearance.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_vehicle_appearance.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_vehicle_appearance.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_vehicle_appearance.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_vehicle_appearance.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_vehicle_appearance.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_vehicle_appearance.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_vehicle_appearance.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_vehicle_appearance.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_vehicle_appearance.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_vehicle_appearance.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_vehicle_appearance.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_vehicle_appearance.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_vehicle_appearance.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.hangar_vehicle_appearance.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_vehicle_appearance.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_vehicle_appearance.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_vehicle_appearance.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_vehicle_appearance.ITurretAndGunAngles

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "destroy", 
    "getGunPitch", 
    "getTurretYaw", 
    "init", 
    "reset", 
    "set"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.hangar_vehicle_appearance.ITurretAndGunAngles.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ITurretAndGunAngles"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.ITurretAndGunAngles.getGunPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ITurretAndGunAngles"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.hangar_vehicle_appearance.ITurretAndGunAngles.getTurretYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ITurretAndGunAngles"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.hangar_vehicle_appearance.ITurretAndGunAngles.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ITurretAndGunAngles"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.hangar_vehicle_appearance.ITurretAndGunAngles.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ITurretAndGunAngles"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.hangar_vehicle_appearance.ITurretAndGunAngles.set

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ITurretAndGunAngles"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.hangar_vehicle_appearance.List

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.List"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.ModelsSetParams

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ModelsSetParams(skin, state, attachments)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "attachments", 
    "skin", 
    "state"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.ModelsSetParams._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.ModelsSetParams._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ModelsSetParams object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.ModelsSetParams._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ModelsSetParams object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.ModelsSetParams.attachments

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.ModelsSetParams.skin

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.ModelsSetParams.state

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.PrefabLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_PrefabLoader__startPrefabLoad", 
    "_cancelPrefabLoadRequests", 
    "_clearLoadingQueue", 
    "_destroy", 
    "_flushLoadingQueue", 
    "isReady", 
    "loadPrefab"
  ], 
  "bases": [
    "cgf_client_common.game_object_holder.GameObjectHolder"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.PrefabLoader._PrefabLoader__startPrefabLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefab, go, vector, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.PrefabLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.PrefabLoader._cancelPrefabLoadRequests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.PrefabLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.PrefabLoader._clearLoadingQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.PrefabLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.PrefabLoader._destroy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.PrefabLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.PrefabLoader._flushLoadingQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.PrefabLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.PrefabLoader.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.PrefabLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.PrefabLoader.loadPrefab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefab, go, vector, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.PrefabLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.PrefabsMapItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "path", 
    "slot"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.PrefabsMapItem.path

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.hangar_vehicle_appearance.PrefabsMapItem"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.PrefabsMapItem.slot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.hangar_vehicle_appearance.PrefabsMapItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.SimpleTurretRotator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_SimpleTurretRotator__ROTATION_TICK_LENGTH", 
    "_SimpleTurretRotator__easing", 
    "_SimpleTurretRotator__easingCls", 
    "_SimpleTurretRotator__isStarted", 
    "_SimpleTurretRotator__onTick", 
    "_SimpleTurretRotator__rotationTime", 
    "_SimpleTurretRotator__targetTurretYaw", 
    "_SimpleTurretRotator__timerID", 
    "_SimpleTurretRotator__turretMatrixAnimator", 
    "_SimpleTurretRotator__turretPitch", 
    "_SimpleTurretRotator__turretTranslation", 
    "_SimpleTurretRotator__turretYaw", 
    "_SimpleTurretRotator__updateTurretMatrix", 
    "_eventsManager", 
    "destroy", 
    "isStarted", 
    "onTurretRotated", 
    "onTurretRotationStarted", 
    "reset", 
    "setEasing", 
    "start", 
    "stop", 
    "turretMatrix", 
    "turretYaw"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.hangar_vehicle_appearance.SimpleTurretRotator._SimpleTurretRotator__onTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.SimpleTurretRotator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Timers and Scheduling

### gui.hangar_vehicle_appearance.SimpleTurretRotator._SimpleTurretRotator__updateTurretMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, yaw, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.SimpleTurretRotator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.hangar_vehicle_appearance.SimpleTurretRotator.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.SimpleTurretRotator"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.SimpleTurretRotator.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.SimpleTurretRotator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.hangar_vehicle_appearance.SimpleTurretRotator.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.SimpleTurretRotator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.hangar_vehicle_appearance.SimpleTurretRotator.setEasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, easingCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.SimpleTurretRotator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.hangar_vehicle_appearance.SimpleTurretRotator.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.SimpleTurretRotator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.hangar_vehicle_appearance.SimpleTurretRotator.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.SimpleTurretRotator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.hangar_vehicle_appearance.SimpleTurretRotator.turretMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.SimpleTurretRotator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.hangar_vehicle_appearance.SimpleTurretRotator.turretYaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.SimpleTurretRotator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.hangar_vehicle_appearance.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.TankNodeNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "CHASSIS_MID_TRAIL", 
    "GUI", 
    "GUN_FIRE", 
    "GUN_INCLINATION", 
    "GUN_JOINT", 
    "GUN_RECOIL", 
    "GUN_RECOIL_L", 
    "GUN_RECOIL_R", 
    "HULL_FIRE_1", 
    "HULL_SWINGING", 
    "TRACK_LEFT_FRONT", 
    "TRACK_LEFT_MID", 
    "TRACK_LEFT_REAR", 
    "TRACK_LEFT_UP_FRONT", 
    "TRACK_LEFT_UP_REAR", 
    "TRACK_RIGHT_FRONT", 
    "TRACK_RIGHT_MID", 
    "TRACK_RIGHT_REAR", 
    "TRACK_RIGHT_UP_FRONT", 
    "TRACK_RIGHT_UP_REAR", 
    "TURRET_JOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.TankPartNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.TankPartNames.getActualNodeNameByPartName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.TankPartNames"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.TankPartNames.getIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.TankPartNames"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.VehicleAppearanceComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "domain", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles, Entities and Components, Equipment and Consumables

### gui.hangar_vehicle_appearance.VehiclePartsTuple

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

VehiclePartsTuple(chassis, hull, turret, gun)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "chassis", 
    "gun", 
    "hull", 
    "turret"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Turrets and Guns, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.VehiclePartsTuple._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.VehiclePartsTuple"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.VehiclePartsTuple._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VehiclePartsTuple object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.VehiclePartsTuple"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.VehiclePartsTuple._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VehiclePartsTuple object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.VehiclePartsTuple"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.VehiclePartsTuple.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.VehiclePartsTuple"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.VehiclePartsTuple.gun

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.VehiclePartsTuple"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.hangar_vehicle_appearance.VehiclePartsTuple.hull

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.VehiclePartsTuple"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.VehiclePartsTuple.turret

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance.VehiclePartsTuple"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.hangar_vehicle_appearance.VehicleShadowManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "activate", 
    "changeCameraMode", 
    "changePlayerTarget", 
    "deactivate", 
    "domain", 
    "reattachCompoundModel", 
    "registerCompoundModel", 
    "unregisterCompoundModel", 
    "updatePlayerTarget", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.VehicleShadowManager.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.VehicleShadowManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.VehicleShadowManager.changeCameraMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.VehicleShadowManager"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Equipment and Consumables, User Interface

### gui.hangar_vehicle_appearance.VehicleShadowManager.changePlayerTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStatic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.VehicleShadowManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.VehicleShadowManager.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.VehicleShadowManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.VehicleShadowManager.reattachCompoundModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, oldCompoundModel, newCompoundModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.VehicleShadowManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.VehicleShadowManager.registerCompoundModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compoundModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.VehicleShadowManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.VehicleShadowManager.unregisterCompoundModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compoundModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.VehicleShadowManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance.VehicleShadowManager.updatePlayerTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compoundModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance.VehicleShadowManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance._CAMERA_MIN_DIST_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance._HANGAR_TURRET_SHIFT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.392699081699

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.hangar_vehicle_appearance._LoadStateNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_LoadStateNotifier__em", 
    "destroy", 
    "isLoaded", 
    "load", 
    "subscribe", 
    "unload", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance._LoadStateNotifier.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance._LoadStateNotifier"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance._LoadStateNotifier.isLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_vehicle_appearance._LoadStateNotifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance._LoadStateNotifier.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance._LoadStateNotifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance._LoadStateNotifier.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onLoadCallback, onUnloadCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance._LoadStateNotifier"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance._LoadStateNotifier.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance._LoadStateNotifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance._LoadStateNotifier.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onLoadCallback, onUnloadCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_vehicle_appearance._LoadStateNotifier"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_vehicle_appearance._PROJECTION_DECAL_OVERLAPPING_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance._SHOULD_CHECK_DECAL_UNDER_GUN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Logging and Diagnostics

### gui.hangar_vehicle_appearance.createVehicleComposition

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.g_currentPreviewVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.g_tankActiveCamouflage

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_vehTypeDescrToSeason", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.active_vehicle.ActiveVehicleSeasonType"
}

**Additional Topics:** Vehicles

### gui.hangar_vehicle_appearance.getExtraSlotMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vDesc, appearance)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.hangar_vehicle_appearance.getObjectSlots

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.hangarCFG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.hasTurretRotator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vDesc)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.hangar_vehicle_appearance.makeCallbackWeak

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.hangar_vehicle_appearance.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Timers and Scheduling

### gui.hangar_vehicle_appearance.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.removeComposition

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_vehicle_appearance.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

## Relationships

- gui.hangar_vehicle_appearance.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.VehicleShadowManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.VehicleShadowManager - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.VehicleShadowManager.changeCameraMode (Runtime class dictionary)
- gui.hangar_vehicle_appearance.VehicleShadowManager - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.VehicleShadowManager.activate (Runtime class dictionary)
- gui.hangar_vehicle_appearance.VehicleShadowManager - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.VehicleShadowManager.updatePlayerTarget (Runtime class dictionary)
- gui.hangar_vehicle_appearance.VehicleShadowManager - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.VehicleShadowManager.deactivate (Runtime class dictionary)
- gui.hangar_vehicle_appearance.VehicleShadowManager - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.VehicleShadowManager.changePlayerTarget (Runtime class dictionary)
- gui.hangar_vehicle_appearance.VehicleShadowManager - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.VehicleShadowManager.registerCompoundModel (Runtime class dictionary)
- gui.hangar_vehicle_appearance.VehicleShadowManager - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.VehicleShadowManager.reattachCompoundModel (Runtime class dictionary)
- gui.hangar_vehicle_appearance.VehicleShadowManager - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.VehicleShadowManager.unregisterCompoundModel (Runtime class dictionary)
- gui.hangar_vehicle_appearance.CameraMovementStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance - **IMPORTS** -> vehicle_systems.camouflages (Runtime module namespace reference)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **INHERITS** -> cgf_client_common.prefab_loader.PrefabLoader (Runtime class __bases__)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getGunNode (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__setGunMatrix (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.isReady (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.onActivate (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.updateAnchorsParams (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.recreate (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.loadState (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.isLoaded (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.setCompositionReady (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorsParams (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getEmblemAnchorHelper (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.rotateTurretForAnchor (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__handleAttachmentsUpdated (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__handleEntityUpdated (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._getColliderType (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._reloadColliderType (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.recreateRequired (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__assembleModel (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._getActiveOutfit (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__onAnimatorsLoaded (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._reset (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._getTurretYaw (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.isDestroyed (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getHullCentralPoint (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.computeVehicleHeight (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.compoundModel (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._cameraPartsIdx (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._recreateLinks (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__setupModel (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.updateAttachments (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__reloadShadowManagerTarget (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._connectCollider (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.getAnchorParams (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.getVehicleCentralPoint (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._getThisVehicleDossierInsigniaRank (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__correctTurretYaw (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorHelperWithId (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.computeVehicleLength (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__applyAttachmentsVisibility (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelperById (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._requestClanDBIDForStickers (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__onAttachmentLoaded (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.remove (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__onClanDBIDRetrieved (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__onItemsCacheSyncCompleted (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.isCompositionReady (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.rotateGunToDefault (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__applyToAnchorLocation (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updateDecals (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__clearCustomLogicComponents (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__doFinalSetup (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._initDirtComponent (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.fashion (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.attachments (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.getCentralPointForArea (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.vehicleState (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsHelpers (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.refresh (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getDecalCorners (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.typeDescriptor (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updateProjectionDecals (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.vehicleStickers (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.fakeShadowDefinedInHullTexture (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.id (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.collisions (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.slotPrefabs (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updateCustomLogicComponents (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.destroy (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.computeFullVehicleLength (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updatePaint (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getAttachedPartIdx (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.updateCustomization (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.rotateGunForAngle (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.getGunPitch (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__onResourcesLoaded (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.outfit (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__onVehicleChanged (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__startBuild (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__reload (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelper (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updateCamouflage (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getStyleProgressionOutfitData (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._getGunPitch (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.modelsSetParams (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__fireResourcesLoadedEvent (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__onSettingsChanged (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__updateStyleProgression (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.filter (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsParams (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__applyCustomization (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance.fashions (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarVehicleAppearance - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarVehicleAppearance._HangarVehicleAppearance__getTurretYawForAnchor (Runtime class dictionary)
- gui.hangar_vehicle_appearance.AnchorHelper - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.hangar_vehicle_appearance.AnchorHelper - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.AnchorHelper._make (Runtime class dictionary)
- gui.hangar_vehicle_appearance.AnchorHelper - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.AnchorHelper._replace (Runtime class dictionary)
- gui.hangar_vehicle_appearance.AnchorHelper - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.AnchorHelper._asdict (Runtime class dictionary)
- gui.hangar_vehicle_appearance.AnchorHelper - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.AnchorHelper.attachedPartIdx (Runtime property descriptor)
- gui.hangar_vehicle_appearance.AnchorHelper - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.AnchorHelper.location (Runtime property descriptor)
- gui.hangar_vehicle_appearance.AnchorHelper - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.AnchorHelper.descriptor (Runtime property descriptor)
- gui.hangar_vehicle_appearance.AnchorHelper - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.AnchorHelper.turretYaw (Runtime property descriptor)
- gui.hangar_vehicle_appearance.AnchorHelper - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.AnchorHelper.partIdx (Runtime property descriptor)
- gui.hangar_vehicle_appearance.TankNodeNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance - **IMPORTS** -> CGF (Runtime module namespace reference)
- gui.hangar_vehicle_appearance.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.VehiclePartsTuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.hangar_vehicle_appearance.VehiclePartsTuple - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.VehiclePartsTuple._make (Runtime class dictionary)
- gui.hangar_vehicle_appearance.VehiclePartsTuple - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.VehiclePartsTuple.hull (Runtime property descriptor)
- gui.hangar_vehicle_appearance.VehiclePartsTuple - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.VehiclePartsTuple._replace (Runtime class dictionary)
- gui.hangar_vehicle_appearance.VehiclePartsTuple - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.VehiclePartsTuple.chassis (Runtime property descriptor)
- gui.hangar_vehicle_appearance.VehiclePartsTuple - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.VehiclePartsTuple._asdict (Runtime class dictionary)
- gui.hangar_vehicle_appearance.VehiclePartsTuple - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.VehiclePartsTuple.turret (Runtime property descriptor)
- gui.hangar_vehicle_appearance.VehiclePartsTuple - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.VehiclePartsTuple.gun (Runtime property descriptor)
- gui.hangar_vehicle_appearance - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.hangar_vehicle_appearance - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.hangar_vehicle_appearance.AnchorLocation - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.hangar_vehicle_appearance.AnchorLocation - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.AnchorLocation.normal (Runtime property descriptor)
- gui.hangar_vehicle_appearance.AnchorLocation - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.AnchorLocation._make (Runtime class dictionary)
- gui.hangar_vehicle_appearance.AnchorLocation - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.AnchorLocation.up (Runtime property descriptor)
- gui.hangar_vehicle_appearance.AnchorLocation - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.AnchorLocation._replace (Runtime class dictionary)
- gui.hangar_vehicle_appearance.AnchorLocation - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.AnchorLocation._asdict (Runtime class dictionary)
- gui.hangar_vehicle_appearance.AnchorLocation - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.AnchorLocation.position (Runtime property descriptor)
- gui.hangar_vehicle_appearance.BaseCustomizationSlot - **INHERITS** -> gui.shared.gui_items.customization.slots.BaseSlot (Runtime class __bases__)
- gui.hangar_vehicle_appearance.BaseCustomizationSlot - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.BaseCustomizationSlot.descriptor (Runtime property descriptor)
- gui.hangar_vehicle_appearance.BaseCustomizationSlot - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.BaseCustomizationSlot.areaId (Runtime property descriptor)
- gui.hangar_vehicle_appearance.BaseCustomizationSlot - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.BaseCustomizationSlot.regionIdx (Runtime property descriptor)
- gui.hangar_vehicle_appearance.BaseCustomizationSlot - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.BaseCustomizationSlot.anchorPosition (Runtime property descriptor)
- gui.hangar_vehicle_appearance.BaseCustomizationSlot - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.BaseCustomizationSlot.anchorDirection (Runtime property descriptor)
- gui.hangar_vehicle_appearance.BaseCustomizationSlot - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.BaseCustomizationSlot.slotId (Runtime property descriptor)
- gui.hangar_vehicle_appearance - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.hangar_vehicle_appearance.Area - **INHERITS** -> vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- gui.hangar_vehicle_appearance.VehicleAppearanceComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.ColliderTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.hangar_vehicle_appearance.TankPartNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.TankPartNames - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- gui.hangar_vehicle_appearance.TankPartNames - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.TankPartNames.getIdx (Runtime class dictionary)
- gui.hangar_vehicle_appearance._LoadStateNotifier - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance._LoadStateNotifier - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance._LoadStateNotifier.load (Runtime class dictionary)
- gui.hangar_vehicle_appearance._LoadStateNotifier - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance._LoadStateNotifier.unload (Runtime class dictionary)
- gui.hangar_vehicle_appearance._LoadStateNotifier - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance._LoadStateNotifier.isLoaded (Runtime property descriptor)
- gui.hangar_vehicle_appearance._LoadStateNotifier - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance._LoadStateNotifier.subscribe (Runtime class dictionary)
- gui.hangar_vehicle_appearance._LoadStateNotifier - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance._LoadStateNotifier.unsubscribe (Runtime class dictionary)
- gui.hangar_vehicle_appearance._LoadStateNotifier - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance._LoadStateNotifier.destroy (Runtime class dictionary)
- gui.hangar_vehicle_appearance - **IMPORTS** -> math (Runtime module namespace reference)
- gui.hangar_vehicle_appearance.ITurretAndGunAngles - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.ITurretAndGunAngles - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ITurretAndGunAngles.reset (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ITurretAndGunAngles - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ITurretAndGunAngles.init (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ITurretAndGunAngles - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ITurretAndGunAngles.set (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ITurretAndGunAngles - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ITurretAndGunAngles.getGunPitch (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ITurretAndGunAngles - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ITurretAndGunAngles.destroy (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ITurretAndGunAngles - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ITurretAndGunAngles.getTurretYaw (Runtime class dictionary)
- gui.hangar_vehicle_appearance.PrefabsMapItem - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.PrefabsMapItem - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.PrefabsMapItem.slot (Runtime property descriptor)
- gui.hangar_vehicle_appearance.PrefabsMapItem - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.PrefabsMapItem.path (Runtime property descriptor)
- gui.hangar_vehicle_appearance.PrefabLoader - **INHERITS** -> cgf_client_common.game_object_holder.GameObjectHolder (Runtime class __bases__)
- gui.hangar_vehicle_appearance.PrefabLoader - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.PrefabLoader._cancelPrefabLoadRequests (Runtime class dictionary)
- gui.hangar_vehicle_appearance.PrefabLoader - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.PrefabLoader.isReady (Runtime class dictionary)
- gui.hangar_vehicle_appearance.PrefabLoader - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.PrefabLoader.loadPrefab (Runtime class dictionary)
- gui.hangar_vehicle_appearance.PrefabLoader - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.PrefabLoader._clearLoadingQueue (Runtime class dictionary)
- gui.hangar_vehicle_appearance.PrefabLoader - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.PrefabLoader._destroy (Runtime class dictionary)
- gui.hangar_vehicle_appearance.PrefabLoader - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.PrefabLoader._flushLoadingQueue (Runtime class dictionary)
- gui.hangar_vehicle_appearance.PrefabLoader - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.PrefabLoader._PrefabLoader__startPrefabLoad (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.buyItems (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.fini (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.createCtx (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.getStyles (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.init (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.getPaints (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.getItems (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.getCtx (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ICustomizationService.sellItem (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ModelsSetParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.hangar_vehicle_appearance.ModelsSetParams - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ModelsSetParams._make (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ModelsSetParams - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ModelsSetParams._replace (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ModelsSetParams - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.ModelsSetParams.state (Runtime property descriptor)
- gui.hangar_vehicle_appearance.ModelsSetParams - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ModelsSetParams._asdict (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ModelsSetParams - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.ModelsSetParams.skin (Runtime property descriptor)
- gui.hangar_vehicle_appearance.ModelsSetParams - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.ModelsSetParams.attachments (Runtime property descriptor)
- gui.hangar_vehicle_appearance - **IMPORTS** -> VehicleStickers (Runtime module namespace reference)
- gui.hangar_vehicle_appearance.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.hangar_vehicle_appearance.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- gui.hangar_vehicle_appearance.List - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.List._gorg (Runtime class dictionary)
- gui.hangar_vehicle_appearance - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.hangar_vehicle_appearance.SimpleTurretRotator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.SimpleTurretRotator - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.SimpleTurretRotator._SimpleTurretRotator__updateTurretMatrix (Runtime class dictionary)
- gui.hangar_vehicle_appearance.SimpleTurretRotator - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.SimpleTurretRotator.stop (Runtime class dictionary)
- gui.hangar_vehicle_appearance.SimpleTurretRotator - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.SimpleTurretRotator.turretMatrix (Runtime property descriptor)
- gui.hangar_vehicle_appearance.SimpleTurretRotator - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.SimpleTurretRotator.setEasing (Runtime class dictionary)
- gui.hangar_vehicle_appearance.SimpleTurretRotator - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.SimpleTurretRotator.reset (Runtime class dictionary)
- gui.hangar_vehicle_appearance.SimpleTurretRotator - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.SimpleTurretRotator.isStarted (Runtime property descriptor)
- gui.hangar_vehicle_appearance.SimpleTurretRotator - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.SimpleTurretRotator.start (Runtime class dictionary)
- gui.hangar_vehicle_appearance.SimpleTurretRotator - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.SimpleTurretRotator.turretYaw (Runtime property descriptor)
- gui.hangar_vehicle_appearance.SimpleTurretRotator - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.SimpleTurretRotator._SimpleTurretRotator__onTick (Runtime class dictionary)
- gui.hangar_vehicle_appearance.SimpleTurretRotator - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.SimpleTurretRotator.destroy (Runtime class dictionary)
- gui.hangar_vehicle_appearance.AnchorParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.hangar_vehicle_appearance.AnchorParams - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.AnchorParams._replace (Runtime class dictionary)
- gui.hangar_vehicle_appearance.AnchorParams - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.AnchorParams._make (Runtime class dictionary)
- gui.hangar_vehicle_appearance.AnchorParams - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.AnchorParams.descriptor (Runtime property descriptor)
- gui.hangar_vehicle_appearance.AnchorParams - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.AnchorParams._asdict (Runtime class dictionary)
- gui.hangar_vehicle_appearance.AnchorParams - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.AnchorParams.id (Runtime property descriptor)
- gui.hangar_vehicle_appearance.AnchorParams - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.AnchorParams.location (Runtime property descriptor)
- gui.hangar_vehicle_appearance - **IMPORTS** -> Vehicular (Runtime module namespace reference)
- gui.hangar_vehicle_appearance.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.hangar_vehicle_appearance.IItemsCache - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.IItemsCache.waitForSync (Runtime property descriptor)
- gui.hangar_vehicle_appearance.IItemsCache - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.IItemsCache.items (Runtime property descriptor)
- gui.hangar_vehicle_appearance.IItemsCache - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.hangar_vehicle_appearance.IItemsCache - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IItemsCache.update (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IItemsCache - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IItemsCache.fini (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IItemsCache - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IItemsCache.init (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IItemsCache - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ApplyArea - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.ApplyArea - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ApplyArea.getAppliedCount (Runtime class dictionary)
- gui.hangar_vehicle_appearance - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.hangar_vehicle_appearance.EmblemSlot - **INHERITS** -> gui.shared.gui_items.customization.slots.BaseSlot (Runtime class __bases__)
- gui.hangar_vehicle_appearance.EmblemSlot - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.EmblemSlot.rayStart (Runtime property descriptor)
- gui.hangar_vehicle_appearance.EmblemSlot - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.EmblemSlot.emblemId (Runtime property descriptor)
- gui.hangar_vehicle_appearance.EmblemSlot - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.EmblemSlot.slotId (Runtime property descriptor)
- gui.hangar_vehicle_appearance.EmblemSlot - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.EmblemSlot.hideIfDamaged (Runtime property descriptor)
- gui.hangar_vehicle_appearance.EmblemSlot - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.EmblemSlot.applyToFabric (Runtime property descriptor)
- gui.hangar_vehicle_appearance.EmblemSlot - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.EmblemSlot.isMirrored (Runtime property descriptor)
- gui.hangar_vehicle_appearance.EmblemSlot - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.EmblemSlot.rayEnd (Runtime property descriptor)
- gui.hangar_vehicle_appearance.EmblemSlot - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.EmblemSlot.rayUp (Runtime property descriptor)
- gui.hangar_vehicle_appearance.EmblemSlot - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.EmblemSlot.isUVProportional (Runtime property descriptor)
- gui.hangar_vehicle_appearance.EmblemSlot - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.EmblemSlot.size (Runtime property descriptor)
- gui.hangar_vehicle_appearance.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.ISettingsCore.isReady (Runtime property descriptor)
- gui.hangar_vehicle_appearance.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ISettingsCore.applySetting (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ISettingsCore.fini (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.hangar_vehicle_appearance.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ISettingsCore.packSettings (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ISettingsCore.clear (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.hangar_vehicle_appearance.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ISettingsCore.init (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ISettingsCore.getSetting (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.ISettingsCore.storages (Runtime property descriptor)
- gui.hangar_vehicle_appearance.ISettingsCore - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.ISettingsCore.options (Runtime property descriptor)
- gui.hangar_vehicle_appearance.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ISettingsCore.applySettings (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.hangar_vehicle_appearance - **EXPOSES_RUNTIME_INSTANCE** -> gui.active_vehicle.ActiveVehicleSeasonType (Instance found in module global namespace)
- gui.hangar_vehicle_appearance.AnchorId - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.hangar_vehicle_appearance.AnchorId - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.AnchorId.slotType (Runtime property descriptor)
- gui.hangar_vehicle_appearance.AnchorId - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.AnchorId._make (Runtime class dictionary)
- gui.hangar_vehicle_appearance.AnchorId - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.AnchorId.areaId (Runtime property descriptor)
- gui.hangar_vehicle_appearance.AnchorId - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.AnchorId._replace (Runtime class dictionary)
- gui.hangar_vehicle_appearance.AnchorId - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.AnchorId._asdict (Runtime class dictionary)
- gui.hangar_vehicle_appearance.AnchorId - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.AnchorId.regionIdx (Runtime property descriptor)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem.setDOFParams (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem.getCameraFlyBy (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem.isCameraAdded (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem.resetCameraTarget (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem.findCameraGameObjectByName (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__onFlybyFinished (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem.activateCameraFlyby (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__interpolateFOV (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem.setMinDist (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__setupCamera (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem.onMappingLoaded (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__onCameraSwitched (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__setupFlightParams (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__startFlight (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__setCameraShift (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__normaliseAngle (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem.isCameraSwitching (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem.switchByCameraName (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__switchByCameraName (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__interpolateDOF (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__activateDOF (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem.enablePlatoonMode (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem.update (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem.activateCamera (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem.cameraExists (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem.moveCamera (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem.tick (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem.onMappingUnloaded (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem.getCurrentCameraName (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem.onCameraAdded (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__onSetFovSetting (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem.switchToTank (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem.enableMovementByMouse (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem.deactivateCameraFlyby (Runtime class dictionary)
- gui.hangar_vehicle_appearance.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.HangarCameraSystem.onOrbitCameraActivated (Runtime class dictionary)
- gui.hangar_vehicle_appearance.AttachmentType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.ActivateContext - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.hangar_vehicle_appearance.ActivateContext - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ActivateContext._replace (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ActivateContext - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ActivateContext._make (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ActivateContext - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.ActivateContext.generalWheelsAnimator (Runtime property descriptor)
- gui.hangar_vehicle_appearance.ActivateContext - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.ActivateContext.collisions (Runtime property descriptor)
- gui.hangar_vehicle_appearance.ActivateContext - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.ActivateContext._asdict (Runtime class dictionary)
- gui.hangar_vehicle_appearance.ActivateContext - **DECLARES_PROPERTY** -> gui.hangar_vehicle_appearance.ActivateContext.dirtComponent (Runtime property descriptor)
- gui.hangar_vehicle_appearance.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance - **IMPORTS** -> math_utils (Runtime module namespace reference)
- gui.hangar_vehicle_appearance - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.hangar_vehicle_appearance - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.hangar_vehicle_appearance - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.hangar_vehicle_appearance.CameraRelatedEvents - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.hangar_vehicle_appearance.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.hangar_vehicle_appearance.TankPartIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.TankPartIndexes - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.TankPartIndexes.getName (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_vehicle_appearance.IGuiItemsFactory - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.hangar_vehicle_appearance.IGuiItemsFactory - **DECLARES_METHOD** -> gui.hangar_vehicle_appearance.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.hangar_vehicle_appearance - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- gui.hangar_vehicle_appearance - **IMPORTS** -> Event (Runtime module namespace reference)