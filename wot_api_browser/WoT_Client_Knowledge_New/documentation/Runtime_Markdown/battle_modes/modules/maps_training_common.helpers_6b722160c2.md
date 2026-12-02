# maps_training_common.helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/maps_training_common.helpers
- **Objects:** 13
- **Updated:** 2026-12-02 11:21:42

## Objects

### maps_training_common.helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/maps_training_common/helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "MAPS_REWARDS_INDEX", 
    "MAX_SCENARIO_PROGRESS", 
    "PROGRESS_DATA_MASK", 
    "VEHICLE_CLASSES", 
    "VEHICLE_CLASS_INDICES", 
    "VEHICLE_TYPE", 
    "absolute_import", 
    "bonus_readers", 
    "extractScenarioProgress", 
    "getMapsTrainingAwards", 
    "getUpdatedScenarioProgress", 
    "listvalues", 
    "packMapsTrainingRewards", 
    "packMapsTrainingScenarios", 
    "unpackMapsTrainingRewards", 
    "unpackMapsTrainingScenarios", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables

### maps_training_common.helpers.MAX_SCENARIO_PROGRESS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### maps_training_common.helpers.PROGRESS_DATA_MASK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### maps_training_common.helpers.VEHICLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL_TEAMS", 
    "ALL_TYPES", 
    "HEAVY", 
    "MEDIUM", 
    "OFFSET", 
    "TEAM1", 
    "TEAM2"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Vehicles

### maps_training_common.helpers.extractScenarioProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (progress, team, veh_type)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### maps_training_common.helpers.getMapsTrainingAwards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mapRewards, historyBestResult, currentResult, mapComplete)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### maps_training_common.helpers.getUpdatedScenarioProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (progress, team, veh_type, new_level)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### maps_training_common.helpers.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### maps_training_common.helpers.packMapsTrainingRewards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### maps_training_common.helpers.packMapsTrainingScenarios

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (scenarios)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### maps_training_common.helpers.unpackMapsTrainingRewards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### maps_training_common.helpers.unpackMapsTrainingScenarios

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (scenarios)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### maps_training_common.helpers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- maps_training_common.helpers - **IMPORTS** -> bonus_readers (Runtime module namespace reference)