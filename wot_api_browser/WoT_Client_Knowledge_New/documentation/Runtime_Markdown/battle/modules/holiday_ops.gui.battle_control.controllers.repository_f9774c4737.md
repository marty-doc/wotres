# holiday_ops.gui.battle_control.controllers.repository

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/holiday_ops.gui.battle_control.controllers.repository
- **Objects:** 12
- **Updated:** 2026-12-02 11:18:29

## Objects

### holiday_ops.gui.battle_control.controllers.repository

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/battle_control/controllers/repository.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ClassicControllersRepository", 
    "HolidayOpsControllerRepository", 
    "HolidayOpsSoundController", 
    "absolute_import", 
    "registerDynamicBattleControllerRepo", 
    "registerHolidayOpsBattleRepo"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.repository.ClassicControllersRepository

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

### holiday_ops.gui.battle_control.controllers.repository.ClassicControllersRepository._getAppearanceCacheController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.repository.ClassicControllersRepository"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.repository.ClassicControllersRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.repository.ClassicControllersRepository"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.repository.HolidayOpsControllerRepository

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

### holiday_ops.gui.battle_control.controllers.repository.HolidayOpsControllerRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.repository.HolidayOpsControllerRepository"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.repository.HolidayOpsSoundController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_HolidayOpsSoundController__hoController", 
    "_initializeSoundPlayers", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.repository.HolidayOpsSoundController._initializeSoundPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.repository.HolidayOpsSoundController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.repository.HolidayOpsSoundController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.repository.HolidayOpsSoundController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.repository.HolidayOpsSoundController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_control.controllers.repository.HolidayOpsSoundController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.repository.registerDynamicBattleControllerRepo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (repoCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.battle_control.controllers.repository.registerHolidayOpsBattleRepo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- holiday_ops.gui.battle_control.controllers.repository.HolidayOpsSoundController - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController (Runtime class __bases__)
- holiday_ops.gui.battle_control.controllers.repository.HolidayOpsSoundController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.repository.HolidayOpsSoundController.stopControl (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.repository.HolidayOpsSoundController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.repository.HolidayOpsSoundController.startControl (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.repository.HolidayOpsSoundController - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.repository.HolidayOpsSoundController._initializeSoundPlayers (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.repository.HolidayOpsControllerRepository - **INHERITS** -> gui.battle_control.controllers.repositories.ClassicControllersRepository (Runtime class __bases__)
- holiday_ops.gui.battle_control.controllers.repository.HolidayOpsControllerRepository - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.repository.HolidayOpsControllerRepository.create (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.repository.ClassicControllersRepository - **INHERITS** -> gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses (Runtime class __bases__)
- holiday_ops.gui.battle_control.controllers.repository.ClassicControllersRepository - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.repository.ClassicControllersRepository._getAppearanceCacheController (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.repository.ClassicControllersRepository - **DECLARES_METHOD** -> holiday_ops.gui.battle_control.controllers.repository.ClassicControllersRepository.create (Runtime class dictionary)