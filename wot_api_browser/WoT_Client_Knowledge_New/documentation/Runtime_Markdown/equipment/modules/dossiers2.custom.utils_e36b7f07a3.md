# dossiers2.custom.utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/dossiers2.custom.utils
- **Objects:** 4
- **Updated:** 2026-12-02 10:58:54

## Objects

### dossiers2.custom.utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dossiers2/custom/utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "absolute_import", 
    "arena_achievements", 
    "getInBattleSeriesIndex", 
    "getVehicleNationID", 
    "isVehicleSPG", 
    "vehicles"
  ]
}

### dossiers2.custom.utils.getInBattleSeriesIndex

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seriesName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### dossiers2.custom.utils.getVehicleNationID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### dossiers2.custom.utils.isVehicleSPG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

## Relationships

- dossiers2.custom.utils - **IMPORTS** -> arena_achievements (Runtime module namespace reference)
- dossiers2.custom.utils - **IMPORTS** -> items.vehicles (Runtime module namespace reference)