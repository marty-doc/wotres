# last_stand.gui.ls_vehicle_role_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.ls_vehicle_role_helper
- **Objects:** 9
- **Updated:** 2026-12-02 11:21:10

## Objects

### last_stand.gui.ls_vehicle_role_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/ls_vehicle_role_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ENEMY_ROLE_TAG_PREFIX", 
    "LSVehicleRoleHelper", 
    "_LSROLE_PREFIX_LEN", 
    "absolute_import", 
    "g_vehicleRoleHelper", 
    "getVehicleRole"
  ]
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.ls_vehicle_role_helper.ENEMY_ROLE_TAG_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lsrole_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_LSVehicleRoleHelper__extractVehicleRole", 
    "_LSVehicleRoleHelper__getReturnValue", 
    "getVehicleRole"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper._LSVehicleRoleHelper__extractVehicleRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper._LSVehicleRoleHelper__getReturnValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper.getVehicleRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.ls_vehicle_role_helper._LSROLE_PREFIX_LEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.ls_vehicle_role_helper.g_vehicleRoleHelper

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_LSVehicleRoleHelper__vehicleRoles", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.ls_vehicle_role_helper.getVehicleRole

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- last_stand.gui.ls_vehicle_role_helper - **EXPOSES_RUNTIME_INSTANCE** -> last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper (Instance found in module global namespace)
- last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper - **DECLARES_METHOD** -> last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper._LSVehicleRoleHelper__getReturnValue (Runtime class dictionary)
- last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper - **DECLARES_METHOD** -> last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper.getVehicleRole (Runtime class dictionary)
- last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper - **DECLARES_METHOD** -> last_stand.gui.ls_vehicle_role_helper.LSVehicleRoleHelper._LSVehicleRoleHelper__extractVehicleRole (Runtime class dictionary)