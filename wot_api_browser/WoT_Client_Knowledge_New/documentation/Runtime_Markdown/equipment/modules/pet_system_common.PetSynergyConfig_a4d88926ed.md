# pet_system_common.PetSynergyConfig

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/pet_system_common.PetSynergyConfig
- **Objects:** 8
- **Updated:** 2026-12-02 11:22:27

## Objects

### pet_system_common.PetSynergyConfig

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/pet_system_common/PetSynergyConfig.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "PetSynergyConfig", 
    "absolute_import", 
    "pc", 
    "typing"
  ]
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### pet_system_common.PetSynergyConfig.PetSynergyConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getSynergeyDecayDays", 
    "getSynergyById", 
    "getSynergyDecayPoints", 
    "getSynergyLevels", 
    "getSynergyPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### pet_system_common.PetSynergyConfig.PetSynergyConfig.getSynergeyDecayDays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pet_system_common.PetSynergyConfig.PetSynergyConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### pet_system_common.PetSynergyConfig.PetSynergyConfig.getSynergyById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, synergyId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pet_system_common.PetSynergyConfig.PetSynergyConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### pet_system_common.PetSynergyConfig.PetSynergyConfig.getSynergyDecayPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pet_system_common.PetSynergyConfig.PetSynergyConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### pet_system_common.PetSynergyConfig.PetSynergyConfig.getSynergyLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, synergyId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pet_system_common.PetSynergyConfig.PetSynergyConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### pet_system_common.PetSynergyConfig.PetSynergyConfig.getSynergyPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, synergyPointType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pet_system_common.PetSynergyConfig.PetSynergyConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### pet_system_common.PetSynergyConfig.pc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "CONFIG_NAME", 
    "DECAY_DAYS", 
    "DECAY_POINTS", 
    "POINTS", 
    "SYNERGIES", 
    "SYNERGY", 
    "SYNERGY_ID", 
    "SYNERGY_LEVELS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

## Relationships

- pet_system_common.PetSynergyConfig.pc - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- pet_system_common.PetSynergyConfig.PetSynergyConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- pet_system_common.PetSynergyConfig.PetSynergyConfig - **DECLARES_METHOD** -> pet_system_common.PetSynergyConfig.PetSynergyConfig.getSynergyById (Runtime class dictionary)
- pet_system_common.PetSynergyConfig.PetSynergyConfig - **DECLARES_METHOD** -> pet_system_common.PetSynergyConfig.PetSynergyConfig.getSynergeyDecayDays (Runtime class dictionary)
- pet_system_common.PetSynergyConfig.PetSynergyConfig - **DECLARES_METHOD** -> pet_system_common.PetSynergyConfig.PetSynergyConfig.getSynergyLevels (Runtime class dictionary)
- pet_system_common.PetSynergyConfig.PetSynergyConfig - **DECLARES_METHOD** -> pet_system_common.PetSynergyConfig.PetSynergyConfig.getSynergyDecayPoints (Runtime class dictionary)
- pet_system_common.PetSynergyConfig.PetSynergyConfig - **DECLARES_METHOD** -> pet_system_common.PetSynergyConfig.PetSynergyConfig.getSynergyPoints (Runtime class dictionary)
- pet_system_common.PetSynergyConfig - **IMPORTS** -> typing (Runtime module namespace reference)