# vehicle_systems.components.vehicle_assembly_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/vehicle_systems.components.vehicle_assembly_manager
- **Objects:** 62
- **Updated:** 2026-12-02 11:23:21

## Objects

### vehicle_systems.components.vehicle_assembly_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicle_systems/components/vehicle_assembly_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "Assembler", 
    "CGF", 
    "ClientWorld", 
    "CompositionReadinessNotifier", 
    "Compound", 
    "DecalsAssembler", 
    "GenericComponents", 
    "GpuDecals", 
    "GunInfoAssembler", 
    "HangarVehicleStateSwitcherSystem", 
    "IS_UE_EDITOR", 
    "ModelStates", 
    "MultiGunRecoilAssembler", 
    "RecoilAssembler", 
    "SwingingAnimationManager", 
    "TankNodeNames", 
    "TankPartNames", 
    "TankRenderMode", 
    "TurretGunRotationAssembler", 
    "TurretJointRotationAssembler", 
    "VariableStorageComponent", 
    "VehicleAssemblySystem", 
    "Vehicular", 
    "_AssemblerData", 
    "_isAlive", 
    "_logger", 
    "absolute_import", 
    "getClientWorld", 
    "logging", 
    "namedtuple", 
    "typing", 
    "veh_comp", 
    "vehicle_variable_storage"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_assembly_manager.Assembler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AccessReactions", 
    "NodeFollowerAccess", 
    "_replaceWithNodeDriver", 
    "assemble", 
    "checkSlotMarker"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_assembly_manager.Assembler._replaceWithNodeDriver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (go, appearance, queue, nodeFollowerAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.Assembler"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_assembly_manager.Assembler.assemble

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.Assembler"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_assembly_manager.Assembler.checkSlotMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.Assembler"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Platform and System Integration

### vehicle_systems.components.vehicle_assembly_manager.ClientWorld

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

### vehicle_systems.components.vehicle_assembly_manager.ClientWorld._member_type_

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
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.ClientWorld"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### vehicle_systems.components.vehicle_assembly_manager.CompositionReadinessNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "assemble", 
    "checkSlotMarker"
  ], 
  "bases": [
    "vehicle_systems.components.vehicle_assembly_manager.Assembler"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_assembly_manager.CompositionReadinessNotifier.assemble

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, slotMarker, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.CompositionReadinessNotifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_assembly_manager.CompositionReadinessNotifier.checkSlotMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.CompositionReadinessNotifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Platform and System Integration

### vehicle_systems.components.vehicle_assembly_manager.DecalsAssembler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_SLOTS", 
    "assemble", 
    "checkSlotMarker"
  ], 
  "bases": [
    "vehicle_systems.components.vehicle_assembly_manager.Assembler"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_assembly_manager.DecalsAssembler.assemble

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, slotMarker, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.DecalsAssembler"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_assembly_manager.DecalsAssembler.checkSlotMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.DecalsAssembler"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Battle Interface and HUD

### vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AccessReactions", 
    "VariableStorageAccess", 
    "_SLOTS", 
    "_isStorageRequired", 
    "assemble", 
    "checkSlotMarker", 
    "update"
  ], 
  "bases": [
    "vehicle_systems.components.vehicle_assembly_manager.Assembler"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler._isStorageRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler.assemble

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, slotMarker, queue, varStorageAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler.checkSlotMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Platform and System Integration

### vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (appearance, varName, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_assembly_manager.HangarVehicleStateSwitcherSystem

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

### vehicle_systems.components.vehicle_assembly_manager.HangarVehicleStateSwitcherSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.HangarVehicleStateSwitcherSystem"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_assembly_manager.IS_UE_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_assembly_manager.ModelStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DESTROYED", 
    "EXPLODED", 
    "UNDAMAGED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_assembly_manager.MultiGunRecoilAssembler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_SLOTS", 
    "assemble", 
    "checkSlotMarker"
  ], 
  "bases": [
    "vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_assembly_manager.MultiGunRecoilAssembler.assemble

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, slotMarker, queue, nodeFollowerAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.MultiGunRecoilAssembler"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_assembly_manager.MultiGunRecoilAssembler.checkSlotMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.MultiGunRecoilAssembler"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Platform and System Integration

### vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AccessReactions", 
    "_SLOTS", 
    "_createComponent", 
    "assemble", 
    "checkSlotMarker"
  ], 
  "bases": [
    "vehicle_systems.components.vehicle_assembly_manager.Assembler"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler._createComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, appearance, queue, nodeFollowerAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler.assemble

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, _, queue, nodeFollowerAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler.checkSlotMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Platform and System Integration

### vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AccessReactions", 
    "LodCalculatorAccess", 
    "TransformAccess", 
    "_SwingingAnimationManager__assembleSwinging", 
    "_SwingingAnimationManager__createSwingingAnimator", 
    "assemble", 
    "checkSlotMarker"
  ], 
  "bases": [
    "vehicle_systems.components.vehicle_assembly_manager.Assembler"
  ]
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager._SwingingAnimationManager__assembleSwinging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, appearance, queue, lodCalculatorAccess, transformAccess, nodeFollowerAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager._SwingingAnimationManager__createSwingingAnimator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager.assemble

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, slotMarker, queue, lodCalculatorAccess, transformAccess, nodeFollowerAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager.checkSlotMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Battle Interface and HUD

### vehicle_systems.components.vehicle_assembly_manager.TankNodeNames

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

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_assembly_manager.TankPartNames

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

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_assembly_manager.TankPartNames.getActualNodeNameByPartName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.TankPartNames"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_assembly_manager.TankPartNames.getIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.TankPartNames"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_assembly_manager.TankRenderMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ARMOR_WIDTH_COLLISION", 
    "CLIENT_COLLISION", 
    "CRASH", 
    "CRASH_COLLISION", 
    "DISABLE", 
    "NORMAL", 
    "OVERLAY_COLLISION", 
    "SERVER_COLLISION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### vehicle_systems.components.vehicle_assembly_manager.TurretGunRotationAssembler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AccessReactions", 
    "_SLOTS", 
    "_TurretGunRotationAssembler__getMatrixProvider", 
    "assemble", 
    "checkSlotMarker"
  ], 
  "bases": [
    "vehicle_systems.components.vehicle_assembly_manager.Assembler"
  ]
}

**Additional Topics:** Turrets and Guns, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_assembly_manager.TurretGunRotationAssembler._TurretGunRotationAssembler__getMatrixProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotName, appearance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.TurretGunRotationAssembler"
}

**Additional Topics:** Turrets and Guns, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_assembly_manager.TurretGunRotationAssembler.assemble

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, slotMarker, queue, nodeFollowerAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.TurretGunRotationAssembler"
}

**Additional Topics:** Turrets and Guns, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_assembly_manager.TurretGunRotationAssembler.checkSlotMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.TurretGunRotationAssembler"
}

**Additional Topics:** Turrets and Guns, Equipment and Consumables, User Interface, Battle Interface and HUD

### vehicle_systems.components.vehicle_assembly_manager.TurretJointRotationAssembler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AccessReactions", 
    "_SLOTS", 
    "_TurretJointRotationAssembler__getMatrixProvider", 
    "assemble", 
    "checkSlotMarker"
  ], 
  "bases": [
    "vehicle_systems.components.vehicle_assembly_manager.Assembler"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Turrets and Guns

### vehicle_systems.components.vehicle_assembly_manager.TurretJointRotationAssembler._TurretJointRotationAssembler__getMatrixProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotName, appearance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.TurretJointRotationAssembler"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Turrets and Guns

### vehicle_systems.components.vehicle_assembly_manager.TurretJointRotationAssembler.assemble

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, slotMarker, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.TurretJointRotationAssembler"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Turrets and Guns

### vehicle_systems.components.vehicle_assembly_manager.TurretJointRotationAssembler.checkSlotMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.TurretJointRotationAssembler"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Platform and System Integration

### vehicle_systems.components.vehicle_assembly_manager.VariableStorageComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getVarVal", 
    "modify"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_assembly_manager.VariableStorageComponent.getVarVal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVarVal(self: cgf_modules.variable_components.VariableStorageComponent, arg0: BW::variables::VariableName) -> rttr::variant

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.VariableStorageComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_assembly_manager.VariableStorageComponent.modify

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

modify(self: cgf_modules.variable_components.VariableStorageComponent, arg0: cgf::GameObject, arg1: BW::variables::VariableName, arg2: BW::variables::VarValue) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.VariableStorageComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_assembly_manager.VehicleAssemblySystem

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

### vehicle_systems.components.vehicle_assembly_manager.VehicleAssemblySystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager.VehicleAssemblySystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_assembly_manager._AssemblerData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_AssemblerData(worldFlags, assembler)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "assembler", 
    "worldFlags"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_assembly_manager._AssemblerData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager._AssemblerData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_assembly_manager._AssemblerData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _AssemblerData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager._AssemblerData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_assembly_manager._AssemblerData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _AssemblerData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager._AssemblerData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_assembly_manager._AssemblerData.assembler

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager._AssemblerData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_assembly_manager._AssemblerData.worldFlags

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_assembly_manager._AssemblerData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_assembly_manager._isAlive

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (appearance)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_assembly_manager._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Platform and System Integration

### vehicle_systems.components.vehicle_assembly_manager.getClientWorld

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_assembly_manager.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

## Relationships

- vehicle_systems.components.vehicle_assembly_manager.HangarVehicleStateSwitcherSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.HangarVehicleStateSwitcherSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.HangarVehicleStateSwitcherSystem.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.ModelStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager - **IMPORTS** -> GpuDecals (Runtime module namespace reference)
- vehicle_systems.components.vehicle_assembly_manager - **IMPORTS** -> vehicle_systems.components.vehicle_variable_storage (Runtime module namespace reference)
- vehicle_systems.components.vehicle_assembly_manager - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler - **INHERITS** -> vehicle_systems.components.vehicle_assembly_manager.Assembler (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler.checkSlotMarker (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler._isStorageRequired (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.GunInfoAssembler.assemble (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager - **IMPORTS** -> Vehicular (Runtime module namespace reference)
- vehicle_systems.components.vehicle_assembly_manager.DecalsAssembler - **INHERITS** -> vehicle_systems.components.vehicle_assembly_manager.Assembler (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.DecalsAssembler - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.DecalsAssembler.checkSlotMarker (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.DecalsAssembler - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.DecalsAssembler.assemble (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.TankNodeNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.MultiGunRecoilAssembler - **INHERITS** -> vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.MultiGunRecoilAssembler - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.MultiGunRecoilAssembler.checkSlotMarker (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.MultiGunRecoilAssembler - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.MultiGunRecoilAssembler.assemble (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.VehicleAssemblySystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.VehicleAssemblySystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.VehicleAssemblySystem.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager - **IMPORTS** -> vehicle_systems.vehicle_composition (Runtime module namespace reference)
- vehicle_systems.components.vehicle_assembly_manager - **IMPORTS** -> logging (Runtime module namespace reference)
- vehicle_systems.components.vehicle_assembly_manager._AssemblerData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager._AssemblerData - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_assembly_manager._AssemblerData.worldFlags (Runtime property descriptor)
- vehicle_systems.components.vehicle_assembly_manager._AssemblerData - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager._AssemblerData._make (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager._AssemblerData - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_assembly_manager._AssemblerData.assembler (Runtime property descriptor)
- vehicle_systems.components.vehicle_assembly_manager._AssemblerData - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager._AssemblerData._replace (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager._AssemblerData - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager._AssemblerData._asdict (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.CompositionReadinessNotifier - **INHERITS** -> vehicle_systems.components.vehicle_assembly_manager.Assembler (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.CompositionReadinessNotifier - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.CompositionReadinessNotifier.assemble (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.CompositionReadinessNotifier - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.CompositionReadinessNotifier.checkSlotMarker (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.Assembler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.Assembler - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.Assembler.checkSlotMarker (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.Assembler - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.Assembler.assemble (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.Assembler - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.Assembler._replaceWithNodeDriver (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.VariableStorageComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.VariableStorageComponent - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.VariableStorageComponent.modify (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.VariableStorageComponent - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.VariableStorageComponent.getVarVal (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.TurretJointRotationAssembler - **INHERITS** -> vehicle_systems.components.vehicle_assembly_manager.Assembler (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.TurretJointRotationAssembler - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.TurretJointRotationAssembler.checkSlotMarker (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.TurretJointRotationAssembler - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.TurretJointRotationAssembler._TurretJointRotationAssembler__getMatrixProvider (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.TurretJointRotationAssembler - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.TurretJointRotationAssembler.assemble (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager - **IMPORTS** -> CGF (Runtime module namespace reference)
- vehicle_systems.components.vehicle_assembly_manager - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- vehicle_systems.components.vehicle_assembly_manager.TurretGunRotationAssembler - **INHERITS** -> vehicle_systems.components.vehicle_assembly_manager.Assembler (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.TurretGunRotationAssembler - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.TurretGunRotationAssembler.checkSlotMarker (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.TurretGunRotationAssembler - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.TurretGunRotationAssembler._TurretGunRotationAssembler__getMatrixProvider (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.TurretGunRotationAssembler - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.TurretGunRotationAssembler.assemble (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.ClientWorld - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.ClientWorld - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.ClientWorld._member_type_ (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager - **INHERITS** -> vehicle_systems.components.vehicle_assembly_manager.Assembler (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager.checkSlotMarker (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager._SwingingAnimationManager__assembleSwinging (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager.assemble (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.SwingingAnimationManager._SwingingAnimationManager__createSwingingAnimator (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager - **IMPORTS** -> Compound (Runtime module namespace reference)
- vehicle_systems.components.vehicle_assembly_manager.TankPartNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.TankPartNames - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.TankPartNames - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.TankPartNames.getIdx (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler - **INHERITS** -> vehicle_systems.components.vehicle_assembly_manager.Assembler (Runtime class __bases__)
- vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler._createComponent (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler.checkSlotMarker (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_assembly_manager.RecoilAssembler.assemble (Runtime class dictionary)
- vehicle_systems.components.vehicle_assembly_manager.TankRenderMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)