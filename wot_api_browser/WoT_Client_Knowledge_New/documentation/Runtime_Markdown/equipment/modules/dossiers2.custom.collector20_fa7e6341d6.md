# dossiers2.custom.collector20

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/dossiers2.custom.collector20
- **Objects:** 9
- **Updated:** 2026-12-02 10:58:53

## Objects

### dossiers2.custom.collector20

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dossiers2/custom/collector20.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "COLLECTOR20_BADGE_IDS", 
    "COLLECTOR20_CONFIG_PATH", 
    "COLLECTOR20_MEDAL_ID", 
    "CONFIG_SECTION", 
    "ResMgr", 
    "SoftException", 
    "_g_collector20Config", 
    "_readConfig", 
    "absolute_import", 
    "getCollector20Config", 
    "loadCollector20Config", 
    "makeVehicleTypeCompDescrByName", 
    "typing"
  ]
}

### dossiers2.custom.collector20.COLLECTOR20_CONFIG_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/collector20.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages, Resources and Configuration

### dossiers2.custom.collector20.COLLECTOR20_MEDAL_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

twoPointZeroCollectorMedal

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.collector20.CONFIG_SECTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

collector20Vehicles

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### dossiers2.custom.collector20.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Logging and Diagnostics

### dossiers2.custom.collector20._readConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### dossiers2.custom.collector20.getCollector20Config

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### dossiers2.custom.collector20.loadCollector20Config

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### dossiers2.custom.collector20.makeVehicleTypeCompDescrByName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

## Relationships

- dossiers2.custom.collector20 - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- dossiers2.custom.collector20 - **IMPORTS** -> typing (Runtime module namespace reference)
- dossiers2.custom.collector20.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)