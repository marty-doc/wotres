# fun_random.gui.prb_control.entities.pre_queue.permissions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.prb_control.entities.pre_queue.permissions
- **Objects:** 23
- **Updated:** 2026-12-02 10:59:50

## Objects

### fun_random.gui.prb_control.entities.pre_queue.permissions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/prb_control/entities/pre_queue/permissions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "FunRandomPermissions", 
    "FunSubModesWatcher", 
    "PreQueuePermissions", 
    "absolute_import", 
    "hasDesiredSubMode"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunRandomPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunRandomPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunRandomPermissions"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.getBattleSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.getDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.getSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.getSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.getSubModesStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.showCommonInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.showSubModeInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.showSubModesInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.startSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.startSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.startSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.stopSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.stopSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.stopSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### fun_random.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### fun_random.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### fun_random.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### fun_random.gui.prb_control.entities.pre_queue.permissions.hasDesiredSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Missions and Objectives

## Relationships

- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.permissions.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunRandomPermissions - **INHERITS** -> gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunRandomPermissions - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.permissions.FunRandomPermissions - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.permissions.FunRandomPermissions.canCreateSquad (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions - **INHERITS** -> gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canChangeVehicle (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canCreateSquad (Runtime class dictionary)