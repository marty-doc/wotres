# vehicle_hierarchy

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicle_hierarchy
- **Objects:** 5
- **Updated:** 2026-12-02 11:23:18

## Objects

### vehicle_hierarchy

- Type: module
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "NetworkVehicleHierarchyMappingComponent", 
    "ReparentToRootOnHierarchyDestroy", 
    "createClientVehicleHierarchy", 
    "removeClientVehicleHierarchy"
  ]
}

**Additional Topics:** Vehicles

### vehicle_hierarchy.NetworkVehicleHierarchyMappingComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Networking and Protocols, Vehicles

### vehicle_hierarchy.ReparentToRootOnHierarchyDestroy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Damage and Destruction, Vehicles

### vehicle_hierarchy.createClientVehicleHierarchy

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

createClientVehicleHierarchy(arg0: cgf::GameObject, arg1: Slot2NetworkID, arg2: bool) -> bool

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Networking and Protocols, Vehicles

### vehicle_hierarchy.removeClientVehicleHierarchy

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

removeClientVehicleHierarchy(arg0: cgf::GameObject) -> bool

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Vehicles

## Relationships

- vehicle_hierarchy.ReparentToRootOnHierarchyDestroy - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- vehicle_hierarchy.NetworkVehicleHierarchyMappingComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)