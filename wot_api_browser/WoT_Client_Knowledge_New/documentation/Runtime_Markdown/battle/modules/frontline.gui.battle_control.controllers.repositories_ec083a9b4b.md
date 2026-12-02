# frontline.gui.battle_control.controllers.repositories

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/frontline.gui.battle_control.controllers.repositories
- **Objects:** 18
- **Updated:** 2026-12-02 10:59:07

## Objects

### frontline.gui.battle_control.controllers.repositories

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/battle_control/controllers/repositories.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "EpicShotsResultSoundsController", 
    "FLAppearanceCacheController", 
    "FLControllersRepository", 
    "_ControllersRepository", 
    "absolute_import", 
    "battle_field_ctrl", 
    "battle_hints_ctrl", 
    "debug_ctrl", 
    "dyn_squad_functional", 
    "epic_maps_ctrl", 
    "epic_missions_ctrl", 
    "epic_team_bases_ctrl", 
    "frontline_respawn_ctrl", 
    "game_notification_ctrl", 
    "perk_ctrl", 
    "progress_circle_ctrl", 
    "registerBattleControllerRepo", 
    "registerFLBattleRepositories"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.repositories.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.repositories.EpicShotsResultSoundsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getDestructibleHitResultSound"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.repositories.EpicShotsResultSoundsController.getDestructibleHitResultSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.repositories.EpicShotsResultSoundsController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.repositories.FLAppearanceCacheController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
  ]
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.repositories.FLControllersRepository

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
    "gui.battle_control.controllers.repositories._ControllersRepository"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.repositories.FLControllersRepository._getAppearanceCacheController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.repositories.FLControllersRepository"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.repositories.FLControllersRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.repositories.FLControllersRepository"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.repositories._ControllersRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ctrls", 
    "addArenaController", 
    "addArenaViewController", 
    "addController", 
    "addViewController", 
    "create", 
    "destroy", 
    "getController"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleControllersRepository"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.repositories._ControllersRepository.addArenaController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.repositories._ControllersRepository"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.repositories._ControllersRepository.addArenaViewController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.repositories._ControllersRepository"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### frontline.gui.battle_control.controllers.repositories._ControllersRepository.addController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.repositories._ControllersRepository"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.repositories._ControllersRepository.addViewController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.repositories._ControllersRepository"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### frontline.gui.battle_control.controllers.repositories._ControllersRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.repositories._ControllersRepository"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.repositories._ControllersRepository.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.repositories._ControllersRepository"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.repositories._ControllersRepository.getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.repositories._ControllersRepository"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.repositories.registerBattleControllerRepo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, repoCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.repositories.registerFLBattleRepositories

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- frontline.gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.battle_field_ctrl (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.battle_hints.controller (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.epic_missions_ctrl (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.debug_ctrl (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.epic_maps_ctrl (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.repositories._ControllersRepository - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleControllersRepository (Runtime class __bases__)
- frontline.gui.battle_control.controllers.repositories._ControllersRepository - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.repositories._ControllersRepository.addArenaViewController (Runtime class dictionary)
- frontline.gui.battle_control.controllers.repositories._ControllersRepository - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.repositories._ControllersRepository.addArenaController (Runtime class dictionary)
- frontline.gui.battle_control.controllers.repositories._ControllersRepository - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.repositories._ControllersRepository.create (Runtime class dictionary)
- frontline.gui.battle_control.controllers.repositories._ControllersRepository - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.repositories._ControllersRepository.addViewController (Runtime class dictionary)
- frontline.gui.battle_control.controllers.repositories._ControllersRepository - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.repositories._ControllersRepository.destroy (Runtime class dictionary)
- frontline.gui.battle_control.controllers.repositories._ControllersRepository - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.repositories._ControllersRepository.addController (Runtime class dictionary)
- frontline.gui.battle_control.controllers.repositories._ControllersRepository - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.repositories._ControllersRepository.getController (Runtime class dictionary)
- frontline.gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.dyn_squad_functional (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.progress_circle_ctrl (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.game_notification_ctrl (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.epic_team_bases_ctrl (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.perk_ctrl (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.repositories - **IMPORTS** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.repositories.EpicShotsResultSoundsController - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController (Runtime class __bases__)
- frontline.gui.battle_control.controllers.repositories.EpicShotsResultSoundsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.repositories.EpicShotsResultSoundsController.getDestructibleHitResultSound (Runtime class dictionary)
- frontline.gui.battle_control.controllers.repositories.FLAppearanceCacheController - **INHERITS** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController (Runtime class __bases__)
- frontline.gui.battle_control.controllers.repositories.FLControllersRepository - **INHERITS** -> gui.battle_control.controllers.repositories._ControllersRepository (Runtime class __bases__)
- frontline.gui.battle_control.controllers.repositories.FLControllersRepository - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.repositories.FLControllersRepository._getAppearanceCacheController (Runtime class dictionary)
- frontline.gui.battle_control.controllers.repositories.FLControllersRepository - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.repositories.FLControllersRepository.create (Runtime class dictionary)