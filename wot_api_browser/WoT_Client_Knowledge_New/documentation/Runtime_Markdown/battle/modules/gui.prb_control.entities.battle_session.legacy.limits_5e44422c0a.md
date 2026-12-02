# gui.prb_control.entities.battle_session.legacy.limits

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.prb_control.entities.battle_session.legacy.limits
- **Objects:** 16
- **Updated:** 2026-12-02 11:15:19

## Objects

### gui.prb_control.entities.battle_session.legacy.limits

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/battle_session/legacy/limits.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BattleSessionLimits", 
    "LimitsCollection", 
    "TeamIsValid", 
    "VehicleIsValid", 
    "VehiclesLevelLimit"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.limits.BattleSessionLimits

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection._getEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection.isMaxCountValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, assigned)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection.isTeamValid

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection.isTeamsValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection.isVehicleValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.battle_session.legacy.limits.TeamIsValid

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.limits.TeamIsValid.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rosters, team, teamLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.TeamIsValid"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.battle_session.legacy.limits.VehicleIsValid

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.battle_session.legacy.limits.VehicleIsValid.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.VehicleIsValid"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.battle_session.legacy.limits.VehiclesLevelLimit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_VehiclesLevelLimit__calculate", 
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.ITeamLimit"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.battle_session.legacy.limits.VehiclesLevelLimit._VehiclesLevelLimit__calculate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rosters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.VehiclesLevelLimit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.battle_session.legacy.limits.VehiclesLevelLimit.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rosters, team, teamLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.limits.VehiclesLevelLimit"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- gui.prb_control.entities.battle_session.legacy.limits.VehicleIsValid - **INHERITS** -> gui.prb_control.entities.base.limits.IVehicleLimit (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.limits.VehicleIsValid - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.limits.VehicleIsValid.check (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.limits.VehiclesLevelLimit - **INHERITS** -> gui.prb_control.entities.base.limits.ITeamLimit (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.limits.VehiclesLevelLimit - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.limits.VehiclesLevelLimit._VehiclesLevelLimit__calculate (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.limits.VehiclesLevelLimit - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.limits.VehiclesLevelLimit.check (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection.isTeamsValid (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection.clear (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection.isVehicleValid (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection._getEntity (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection.isTeamValid (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.limits.LimitsCollection.isMaxCountValid (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.limits.BattleSessionLimits - **INHERITS** -> gui.prb_control.entities.base.limits.LimitsCollection (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.limits.TeamIsValid - **INHERITS** -> gui.prb_control.entities.base.limits.AbstractTeamIsValid (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.limits.TeamIsValid - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.limits.TeamIsValid.check (Runtime class dictionary)