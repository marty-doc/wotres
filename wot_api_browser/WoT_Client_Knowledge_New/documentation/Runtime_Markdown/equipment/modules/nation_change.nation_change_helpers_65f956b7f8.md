# nation_change.nation_change_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/nation_change.nation_change_helpers
- **Objects:** 25
- **Updated:** 2026-12-02 11:22:05

## Objects

### nation_change.nation_change_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/nation_change/nation_change_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "MAIN_VEHICLE_INDEX", 
    "NationalGroupDataAccumulator", 
    "VEHICLE_EXTRA_SETTING_FLAG", 
    "absolute_import", 
    "activeInNationGroup", 
    "add", 
    "contains", 
    "getGroupByVehCompactDescr", 
    "getGroupByVehTypeCompactDescr", 
    "getGroupByVehicleDescr", 
    "getGroupByVehicleType", 
    "getMainVehicleInNationGroup", 
    "getMainVehicleInNationGroupByVehTypeCD", 
    "getNationGroupID", 
    "getVehiclesInNationGroup", 
    "hasNationGroup", 
    "hasNationGroupByVehicleType", 
    "isInSameGroup", 
    "isMainInNationGroup", 
    "isMainInNationGroupSafe", 
    "iterInventoryVehiclesInNationGroup", 
    "iterVehTypeCDsInNationGroup", 
    "iterVehiclesWithNationGroupInOrder", 
    "nation_change", 
    "reduce", 
    "typing", 
    "vehicles"
  ]
}

### nation_change.nation_change_helpers.MAIN_VEHICLE_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### nation_change.nation_change_helpers.NationalGroupDataAccumulator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### nation_change.nation_change_helpers.NationalGroupDataAccumulator.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "nation_change.nation_change_helpers.NationalGroupDataAccumulator"
}

### nation_change.nation_change_helpers.VEHICLE_EXTRA_SETTING_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "NONE", 
    "NOT_ACTIVE_IN_NATION_GROUP", 
    "WIPE_MASK"
  ], 
  "bases": []
}

**Additional Topics:** Vehicles

### nation_change.nation_change_helpers.activeInNationGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (flag)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### nation_change.nation_change_helpers.add

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

add(a, b) -- Same as a + b.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### nation_change.nation_change_helpers.contains

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

contains(a, b) -- Same as b in a (note reversed operands).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### nation_change.nation_change_helpers.getGroupByVehCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehCompactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### nation_change.nation_change_helpers.getGroupByVehTypeCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehTypeCompactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### nation_change.nation_change_helpers.getGroupByVehicleDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### nation_change.nation_change_helpers.getGroupByVehicleType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### nation_change.nation_change_helpers.getMainVehicleInNationGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationGroupID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### nation_change.nation_change_helpers.getMainVehicleInNationGroupByVehTypeCD

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehTypeCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### nation_change.nation_change_helpers.getNationGroupID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### nation_change.nation_change_helpers.getVehiclesInNationGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (groupId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### nation_change.nation_change_helpers.hasNationGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehCompactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### nation_change.nation_change_helpers.hasNationGroupByVehicleType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### nation_change.nation_change_helpers.isInSameGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehTypeNameFrom, vehTypeNameTo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### nation_change.nation_change_helpers.isMainInNationGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### nation_change.nation_change_helpers.isMainInNationGroupSafe

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### nation_change.nation_change_helpers.iterInventoryVehiclesInNationGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (funcGetVehicleInvID, theVehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### nation_change.nation_change_helpers.iterVehTypeCDsInNationGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (requestVehTypeCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### nation_change.nation_change_helpers.iterVehiclesWithNationGroupInOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehTypeCompDescrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### nation_change.nation_change_helpers.reduce

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

reduce(function, sequence[, initial]) -> value

Apply a function of two arguments cumulatively to the items of a sequence,
from left to right, so as to reduce the sequence to a single value.
For example, reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates
((((1+2)+3)+4)+5).  If initial is present, it is placed before the items
of the sequence in the calculation, and serves as a default when the
sequence is empty.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- nation_change.nation_change_helpers - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- nation_change.nation_change_helpers.NationalGroupDataAccumulator - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- nation_change.nation_change_helpers.NationalGroupDataAccumulator - **DECLARES_METHOD** -> nation_change.nation_change_helpers.NationalGroupDataAccumulator.get (Runtime class dictionary)
- nation_change.nation_change_helpers - **IMPORTS** -> nation_change (Runtime module namespace reference)
- nation_change.nation_change_helpers - **IMPORTS** -> typing (Runtime module namespace reference)