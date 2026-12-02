# ItemRestore

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/ItemRestore
- **Objects:** 3
- **Updated:** 2026-12-02 10:56:55

## Objects

### ItemRestore

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/ItemRestore.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "RESTORE_VEHICLE_TYPE", 
    "getVehicleRestorePrice"
  ]
}

**Additional Topics:** Store and Purchases

### ItemRestore.RESTORE_VEHICLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ACTION", 
    "PREMIUM"
  ], 
  "bases": []
}

**Additional Topics:** Store and Purchases, Vehicles

### ItemRestore.getVehicleRestorePrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defaultBuyPrice, exchangeRate, sellPriceFactor, sellToRestoreFactor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases, Vehicles
