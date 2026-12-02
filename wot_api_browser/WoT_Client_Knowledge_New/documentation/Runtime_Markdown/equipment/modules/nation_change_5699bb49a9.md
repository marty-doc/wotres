# nation_change

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/nation_change
- **Objects:** 13
- **Updated:** 2026-12-02 11:22:05

## Objects

### nation_change

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/nation_change/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CONFIG_XML_PATH", 
    "ITEM_DEFS_PATH", 
    "NationChangeSettings", 
    "PDATA_NATION_CHANGE_VEHICLE_DOSSIER_KEY", 
    "UNDEFINED_ID", 
    "absolute_import", 
    "findVehicleNationGroupId", 
    "g_settings", 
    "init", 
    "nation_change_helpers"
  ]
}

### nation_change.CONFIG_XML_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/nation_change.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages, Resources and Configuration

### nation_change.ITEM_DEFS_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages

### nation_change.NationChangeSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_NationChangeSettings__readSettings", 
    "findVehicleGroup", 
    "getGroupById", 
    "iterGroups"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### nation_change.NationChangeSettings._NationChangeSettings__readSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (xmlPath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "nation_change.NationChangeSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### nation_change.NationChangeSettings.findVehicleGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "nation_change.NationChangeSettings"
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### nation_change.NationChangeSettings.getGroupById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "nation_change.NationChangeSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### nation_change.NationChangeSettings.iterGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "nation_change.NationChangeSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### nation_change.PDATA_NATION_CHANGE_VEHICLE_DOSSIER_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

nationChangeVehicleDossier

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicles

### nation_change.UNDEFINED_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### nation_change.findVehicleNationGroupId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleTypeName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### nation_change.g_settings

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_NationChangeSettings__groupById", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "nation_change.NationChangeSettings.NationChangeSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### nation_change.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingsXml=scripts/item_defs/nation_change.xml)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- nation_change.NationChangeSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- nation_change.NationChangeSettings - **DECLARES_METHOD** -> nation_change.NationChangeSettings.findVehicleGroup (Runtime class dictionary)
- nation_change.NationChangeSettings - **DECLARES_METHOD** -> nation_change.NationChangeSettings.getGroupById (Runtime class dictionary)
- nation_change.NationChangeSettings - **DECLARES_METHOD** -> nation_change.NationChangeSettings._NationChangeSettings__readSettings (Runtime class dictionary)
- nation_change.NationChangeSettings - **DECLARES_METHOD** -> nation_change.NationChangeSettings.iterGroups (Runtime class dictionary)
- nation_change - **EXPOSES_RUNTIME_INSTANCE** -> nation_change.NationChangeSettings.NationChangeSettings (Instance found in module global namespace)
- nation_change - **IMPORTS** -> nation_change.nation_change_helpers (Runtime module namespace reference)