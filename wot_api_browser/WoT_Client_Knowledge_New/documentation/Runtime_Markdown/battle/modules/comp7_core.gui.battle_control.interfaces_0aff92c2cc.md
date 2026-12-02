# comp7_core.gui.battle_control.interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7_core.gui.battle_control.interfaces
- **Objects:** 14
- **Updated:** 2026-12-02 10:58:32

## Objects

### comp7_core.gui.battle_control.interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/comp7_core/gui/battle_control/interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IArenaLoadController", 
    "IComp7VOIPController", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.interfaces.IArenaLoadController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "arenaLoadCompleted", 
    "getCtrlScope", 
    "spaceLoadCompleted", 
    "spaceLoadStarted", 
    "updateSpaceLoadProgress"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.interfaces.IArenaLoadController.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.interfaces.IArenaLoadController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.interfaces.IArenaLoadController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.interfaces.IArenaLoadController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.interfaces.IArenaLoadController.spaceLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.interfaces.IArenaLoadController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.interfaces.IArenaLoadController.spaceLoadStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.interfaces.IArenaLoadController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.interfaces.IArenaLoadController.updateSpaceLoadProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.interfaces.IArenaLoadController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.interfaces.IComp7VOIPController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "isJoined", 
    "isTeamChannelAvailable", 
    "isTeamVoipEnabled", 
    "isVoipEnabled", 
    "isVoipSupported", 
    "toggleChannelConnection"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.interfaces.IComp7VOIPController.isJoined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.interfaces.IComp7VOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.interfaces.IComp7VOIPController.isTeamChannelAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.interfaces.IComp7VOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.interfaces.IComp7VOIPController.isTeamVoipEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.interfaces.IComp7VOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.interfaces.IComp7VOIPController.isVoipEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.interfaces.IComp7VOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.interfaces.IComp7VOIPController.isVoipSupported

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.interfaces.IComp7VOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.interfaces.IComp7VOIPController.toggleChannelConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.interfaces.IComp7VOIPController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

## Relationships

- comp7_core.gui.battle_control.interfaces.IArenaLoadController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- comp7_core.gui.battle_control.interfaces.IArenaLoadController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.interfaces.IArenaLoadController.spaceLoadStarted (Runtime class dictionary)
- comp7_core.gui.battle_control.interfaces.IArenaLoadController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.interfaces.IArenaLoadController.getCtrlScope (Runtime class dictionary)
- comp7_core.gui.battle_control.interfaces.IArenaLoadController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.interfaces.IArenaLoadController.arenaLoadCompleted (Runtime class dictionary)
- comp7_core.gui.battle_control.interfaces.IArenaLoadController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.interfaces.IArenaLoadController.spaceLoadCompleted (Runtime class dictionary)
- comp7_core.gui.battle_control.interfaces.IArenaLoadController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.interfaces.IArenaLoadController.updateSpaceLoadProgress (Runtime class dictionary)
- comp7_core.gui.battle_control.interfaces.IComp7VOIPController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- comp7_core.gui.battle_control.interfaces.IComp7VOIPController - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.interfaces.IComp7VOIPController.isJoined (Runtime property descriptor)
- comp7_core.gui.battle_control.interfaces.IComp7VOIPController - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.interfaces.IComp7VOIPController.isTeamChannelAvailable (Runtime property descriptor)
- comp7_core.gui.battle_control.interfaces.IComp7VOIPController - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.interfaces.IComp7VOIPController.isTeamVoipEnabled (Runtime property descriptor)
- comp7_core.gui.battle_control.interfaces.IComp7VOIPController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.interfaces.IComp7VOIPController.toggleChannelConnection (Runtime class dictionary)
- comp7_core.gui.battle_control.interfaces.IComp7VOIPController - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.interfaces.IComp7VOIPController.isVoipSupported (Runtime property descriptor)
- comp7_core.gui.battle_control.interfaces.IComp7VOIPController - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.interfaces.IComp7VOIPController.isVoipEnabled (Runtime property descriptor)