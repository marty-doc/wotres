# helpers.laser_sight_matrix_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.laser_sight_matrix_provider
- **Objects:** 4
- **Updated:** 2026-12-02 11:18:17

## Objects

### helpers.laser_sight_matrix_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/laser_sight_matrix_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "LaserSightMatrixProvider", 
    "Math", 
    "absolute_import"
  ]
}

### helpers.laser_sight_matrix_provider.LaserSightMatrixProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_LaserSightMatrixProvider__beamLength", 
    "_LaserSightMatrixProvider__beamMatrix", 
    "beamLength", 
    "beamMatrix"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.laser_sight_matrix_provider.LaserSightMatrixProvider.beamLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "helpers.laser_sight_matrix_provider.LaserSightMatrixProvider"
}

### helpers.laser_sight_matrix_provider.LaserSightMatrixProvider.beamMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "helpers.laser_sight_matrix_provider.LaserSightMatrixProvider"
}

## Relationships

- helpers.laser_sight_matrix_provider.LaserSightMatrixProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.laser_sight_matrix_provider.LaserSightMatrixProvider - **DECLARES_PROPERTY** -> helpers.laser_sight_matrix_provider.LaserSightMatrixProvider.beamMatrix (Runtime property descriptor)
- helpers.laser_sight_matrix_provider.LaserSightMatrixProvider - **DECLARES_PROPERTY** -> helpers.laser_sight_matrix_provider.LaserSightMatrixProvider.beamLength (Runtime property descriptor)
- helpers.laser_sight_matrix_provider - **IMPORTS** -> Math (Runtime module namespace reference)