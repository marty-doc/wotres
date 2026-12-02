# gui.battle_control.controllers.interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.interfaces
- **Objects:** 10
- **Updated:** 2026-12-02 11:04:07

## Objects

### gui.battle_control.controllers.interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "IBattleController", 
    "IBattleControllersRepository"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.interfaces.IBattleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.interfaces.IBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.interfaces.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.interfaces.IBattleController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.interfaces.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.interfaces.IBattleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.interfaces.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.interfaces.IBattleControllersRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "addController", 
    "create", 
    "destroy", 
    "getController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.interfaces.IBattleControllersRepository.addController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.interfaces.IBattleControllersRepository"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.interfaces.IBattleControllersRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.interfaces.IBattleControllersRepository"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.interfaces.IBattleControllersRepository.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.interfaces.IBattleControllersRepository"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.interfaces.IBattleControllersRepository.getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.interfaces.IBattleControllersRepository"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.controllers.interfaces.IBattleControllersRepository - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.interfaces.IBattleControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.interfaces.IBattleControllersRepository.getController (Runtime class dictionary)
- gui.battle_control.controllers.interfaces.IBattleControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.interfaces.IBattleControllersRepository.addController (Runtime class dictionary)
- gui.battle_control.controllers.interfaces.IBattleControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.interfaces.IBattleControllersRepository.destroy (Runtime class dictionary)
- gui.battle_control.controllers.interfaces.IBattleControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.interfaces.IBattleControllersRepository.create (Runtime class dictionary)
- gui.battle_control.controllers.interfaces.IBattleController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.interfaces.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.interfaces.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.interfaces.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.interfaces.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.interfaces.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.interfaces.IBattleController.stopControl (Runtime class dictionary)