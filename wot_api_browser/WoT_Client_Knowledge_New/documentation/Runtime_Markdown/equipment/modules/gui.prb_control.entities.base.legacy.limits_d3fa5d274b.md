# gui.prb_control.entities.base.legacy.limits

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.base.legacy.limits
- **Objects:** 13
- **Updated:** 2026-12-02 11:15:08

## Objects

### gui.prb_control.entities.base.legacy.limits

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/legacy/limits.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "LegacyLimits", 
    "LimitsCollection", 
    "TeamIsValid", 
    "VehicleIsValid"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.limits.LegacyLimits

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.limits.LimitsCollection"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.limits.LimitsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_getEntity", 
    "clear", 
    "isMaxCountValid", 
    "isTeamValid", 
    "isTeamsValid", 
    "isVehicleValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.limits.LimitsCollection._getEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.limits.LimitsCollection"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.legacy.limits.LimitsCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.limits.LimitsCollection"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.limits.LimitsCollection.isMaxCountValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, assigned)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.limits.LimitsCollection"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.limits.LimitsCollection.isTeamValid

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.limits.LimitsCollection"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.limits.LimitsCollection.isTeamsValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.limits.LimitsCollection"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.limits.LimitsCollection.isVehicleValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.limits.LimitsCollection"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.legacy.limits.TeamIsValid

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.AbstractTeamIsValid"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.limits.TeamIsValid.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rosters, team, teamLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.limits.TeamIsValid"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.legacy.limits.VehicleIsValid

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.IVehicleLimit"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.legacy.limits.VehicleIsValid.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.limits.VehicleIsValid"
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.prb_control.entities.base.legacy.limits.VehicleIsValid - **INHERITS** -> gui.prb_control.entities.base.limits.IVehicleLimit (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.limits.VehicleIsValid - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.limits.VehicleIsValid.check (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.limits.LimitsCollection - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.limits.LimitsCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.limits.LimitsCollection.isTeamsValid (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.limits.LimitsCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.limits.LimitsCollection.clear (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.limits.LimitsCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.limits.LimitsCollection.isVehicleValid (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.limits.LimitsCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.limits.LimitsCollection._getEntity (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.limits.LimitsCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.limits.LimitsCollection.isTeamValid (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.limits.LimitsCollection - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.limits.LimitsCollection.isMaxCountValid (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.limits.LegacyLimits - **INHERITS** -> gui.prb_control.entities.base.limits.LimitsCollection (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.limits.TeamIsValid - **INHERITS** -> gui.prb_control.entities.base.limits.AbstractTeamIsValid (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.limits.TeamIsValid - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.limits.TeamIsValid.check (Runtime class dictionary)