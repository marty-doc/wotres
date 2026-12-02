# gui.game_control.rts_battles_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.game_control.rts_battles_controller
- **Objects:** 5
- **Updated:** 2026-12-02 11:05:29

## Objects

### gui.game_control.rts_battles_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/rts_battles_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IRTSBattlesController", 
    "RTSBattlesController", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.rts_battles_controller.IRTSBattlesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isVisible"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.rts_battles_controller.IRTSBattlesController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rts_battles_controller.IRTSBattlesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.rts_battles_controller.RTSBattlesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "isVisible"
  ], 
  "bases": [
    "skeletons.gui.game_control.IRTSBattlesController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.rts_battles_controller.RTSBattlesController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rts_battles_controller.RTSBattlesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.game_control.rts_battles_controller.RTSBattlesController - **INHERITS** -> skeletons.gui.game_control.IRTSBattlesController (Runtime class __bases__)
- gui.game_control.rts_battles_controller.RTSBattlesController - **DECLARES_METHOD** -> gui.game_control.rts_battles_controller.RTSBattlesController.isVisible (Runtime class dictionary)
- gui.game_control.rts_battles_controller.IRTSBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.rts_battles_controller.IRTSBattlesController - **DECLARES_METHOD** -> gui.game_control.rts_battles_controller.IRTSBattlesController.isVisible (Runtime class dictionary)