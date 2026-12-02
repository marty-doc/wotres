# dossiers2.custom.helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/dossiers2.custom.helpers
- **Objects:** 25
- **Updated:** 2026-12-02 10:58:54

## Objects

### dossiers2.custom.helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dossiers2/custom/helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "ALL_NATIONS_INDEX", 
    "BONUS_MERGERS", 
    "COLLECTOR20_BADGE_IDS", 
    "COLLECTOR20_MEDAL_ID", 
    "DB_ID_TO_RECORD", 
    "INVOICE_EMITTER", 
    "LOG_SENTRY", 
    "RECORDS", 
    "RECORD_DB_IDS", 
    "RECORD_INDICES", 
    "absolute_import", 
    "convertDBIdToDossierPath", 
    "convertDossierPathToDBId", 
    "getAchievementsCache", 
    "getAllCollectorVehicles", 
    "getCache", 
    "getCollector20Config", 
    "getCollector20Requirements", 
    "getMechanicEngineerRequirements", 
    "getRecordMaxValue", 
    "getTankExpertRequirements", 
    "getVehicleCollectorRequirements", 
    "processAchievements20", 
    "time", 
    "typing", 
    "updateMechanicEngineer", 
    "updateRareAchievements", 
    "updateTankExpert", 
    "updateVehicleBoughtListAchievements", 
    "updateVehicleCollector", 
    "updateVehicleCollector20", 
    "viewitems", 
    "viewvalues"
  ]
}

### dossiers2.custom.helpers.ALL_NATIONS_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### dossiers2.custom.helpers.COLLECTOR20_MEDAL_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

twoPointZeroCollectorMedal

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.helpers.INVOICE_EMITTER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTION_APPLIER", 
    "BACKYARD", 
    "CN_BUY", 
    "CN_GIFT", 
    "COMMUNITY", 
    "DEVELOPMENT", 
    "NEGATIVE", 
    "PAYMENT_SYSTEM", 
    "PORTAL", 
    "PSS", 
    "RANGE", 
    "WG", 
    "WGCW", 
    "WOTRP"
  ], 
  "bases": []
}

**Additional Topics:** Sound and Audio

### dossiers2.custom.helpers.LOG_SENTRY

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.helpers.convertDBIdToDossierPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### dossiers2.custom.helpers.convertDossierPathToDBId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### dossiers2.custom.helpers.getAchievementsCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### dossiers2.custom.helpers.getAllCollectorVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID=-1)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### dossiers2.custom.helpers.getCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.helpers.getCollector20Config

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### dossiers2.custom.helpers.getCollector20Requirements

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (inventoryVehicles)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.helpers.getMechanicEngineerRequirements

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.helpers.getRecordMaxValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (block, record)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.helpers.getTankExpertRequirements

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### dossiers2.custom.helpers.getVehicleCollectorRequirements

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### dossiers2.custom.helpers.processAchievements20

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierDescr, receivedItemCompDescrs, item, invoiceProcessor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Progression and Economy

### dossiers2.custom.helpers.updateMechanicEngineer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierDescr, defaultUnlocks, unlocks, nationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.helpers.updateRareAchievements

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierDescr, achievements)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### dossiers2.custom.helpers.updateTankExpert

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierDescr, vehTypeFrags, nationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### dossiers2.custom.helpers.updateVehicleBoughtListAchievements

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierDescr, vehDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Vehicles

### dossiers2.custom.helpers.updateVehicleCollector

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierDescr, inventoryVehicles, nationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### dossiers2.custom.helpers.updateVehicleCollector20

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierDescr, inventoryVehicles)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### dossiers2.custom.helpers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### dossiers2.custom.helpers.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- dossiers2.custom.helpers - **IMPORTS** -> time (Runtime module namespace reference)
- dossiers2.custom.helpers - **IMPORTS** -> typing (Runtime module namespace reference)