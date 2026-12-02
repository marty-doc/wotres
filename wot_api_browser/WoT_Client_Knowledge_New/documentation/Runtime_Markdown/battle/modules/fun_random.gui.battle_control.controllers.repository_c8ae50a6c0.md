# fun_random.gui.battle_control.controllers.repository

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/fun_random.gui.battle_control.controllers.repository
- **Objects:** 7
- **Updated:** 2026-12-02 10:59:20

## Objects

### fun_random.gui.battle_control.controllers.repository

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/battle_control/controllers/repository.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ClassicControllersRepository", 
    "FunRandomControllerRepository", 
    "absolute_import", 
    "createFunRandomBattleSoundsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_control.controllers.repository.ClassicControllersRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getAppearanceCacheController", 
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_control.controllers.repository.ClassicControllersRepository._getAppearanceCacheController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_control.controllers.repository.ClassicControllersRepository"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_control.controllers.repository.ClassicControllersRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_control.controllers.repository.ClassicControllersRepository"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_control.controllers.repository.FunRandomControllerRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.ClassicControllersRepository"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_control.controllers.repository.FunRandomControllerRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_control.controllers.repository.FunRandomControllerRepository"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_control.controllers.repository.createFunRandomBattleSoundsController

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (setup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- fun_random.gui.battle_control.controllers.repository.ClassicControllersRepository - **INHERITS** -> gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses (Runtime class __bases__)
- fun_random.gui.battle_control.controllers.repository.ClassicControllersRepository - **DECLARES_METHOD** -> fun_random.gui.battle_control.controllers.repository.ClassicControllersRepository._getAppearanceCacheController (Runtime class dictionary)
- fun_random.gui.battle_control.controllers.repository.ClassicControllersRepository - **DECLARES_METHOD** -> fun_random.gui.battle_control.controllers.repository.ClassicControllersRepository.create (Runtime class dictionary)
- fun_random.gui.battle_control.controllers.repository.FunRandomControllerRepository - **INHERITS** -> gui.battle_control.controllers.repositories.ClassicControllersRepository (Runtime class __bases__)
- fun_random.gui.battle_control.controllers.repository.FunRandomControllerRepository - **DECLARES_METHOD** -> fun_random.gui.battle_control.controllers.repository.FunRandomControllerRepository.create (Runtime class dictionary)