# story_mode.gui.prb_control.entities.pre_queue.permissions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode.gui.prb_control.entities.pre_queue.permissions
- **Objects:** 6
- **Updated:** 2026-12-02 11:22:59

## Objects

### story_mode.gui.prb_control.entities.pre_queue.permissions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/prb_control/entities/pre_queue/permissions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "PreQueuePermissions", 
    "StoryModePermissions", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### story_mode.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions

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

### story_mode.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### story_mode.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### story_mode.gui.prb_control.entities.pre_queue.permissions.StoryModePermissions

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

### story_mode.gui.prb_control.entities.pre_queue.permissions.StoryModePermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.permissions.StoryModePermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Missions and Objectives

## Relationships

- story_mode.gui.prb_control.entities.pre_queue.permissions.StoryModePermissions - **INHERITS** -> gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.permissions.StoryModePermissions - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.permissions.StoryModePermissions.canCreateSquad (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions - **INHERITS** -> gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canChangeVehicle (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canCreateSquad (Runtime class dictionary)