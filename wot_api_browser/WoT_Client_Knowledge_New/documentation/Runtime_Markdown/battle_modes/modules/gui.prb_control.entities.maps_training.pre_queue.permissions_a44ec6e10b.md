# gui.prb_control.entities.maps_training.pre_queue.permissions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.prb_control.entities.maps_training.pre_queue.permissions
- **Objects:** 6
- **Updated:** 2026-12-02 11:15:28

## Objects

### gui.prb_control.entities.maps_training.pre_queue.permissions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/maps_training/pre_queue/permissions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "MapsTrainingPermissions", 
    "PreQueuePermissions"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.maps_training.pre_queue.permissions.MapsTrainingPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.maps_training.pre_queue.permissions.MapsTrainingPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.permissions.MapsTrainingPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.maps_training.pre_queue.permissions.PreQueuePermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "canChangeVehicle", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.permissions.IPrbPermissions"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.maps_training.pre_queue.permissions.PreQueuePermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.permissions.PreQueuePermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.maps_training.pre_queue.permissions.PreQueuePermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.permissions.PreQueuePermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Missions and Objectives

## Relationships

- gui.prb_control.entities.maps_training.pre_queue.permissions.PreQueuePermissions - **INHERITS** -> gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.permissions.PreQueuePermissions - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.permissions.PreQueuePermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.permissions.PreQueuePermissions - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.permissions.PreQueuePermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.permissions.MapsTrainingPermissions - **INHERITS** -> gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.permissions.MapsTrainingPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.permissions.MapsTrainingPermissions.canCreateSquad (Runtime class dictionary)