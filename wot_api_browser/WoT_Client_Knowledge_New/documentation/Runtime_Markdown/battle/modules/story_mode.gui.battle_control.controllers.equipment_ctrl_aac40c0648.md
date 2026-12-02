# story_mode.gui.battle_control.controllers.equipment_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/story_mode.gui.battle_control.controllers.equipment_ctrl
- **Objects:** 27
- **Updated:** 2026-12-02 11:22:52

## Objects

### story_mode.gui.battle_control.controllers.equipment_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipment_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ABILITY_CANT_ACTIVATE_SOUND", 
    "ABILITY_ON_COOLDOWN_ACTIVATION_ERROR_KEY", 
    "ABILITY_ON_COOLDOWN_SOUND", 
    "ARENA_BONUS_TYPE", 
    "EquipmentsReplayPlayer", 
    "Optional", 
    "RECON_ABILITY", 
    "STAGES", 
    "SoundGroups", 
    "StoryModeEquipmentsController", 
    "StoryModeReplayEquipmentsController", 
    "TYPE_CHECKING", 
    "Tuple", 
    "absolute_import", 
    "avatar_getter", 
    "equipment_ctrl", 
    "register"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipment_ctrl.ABILITY_CANT_ACTIVATE_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_ability_cant_activate

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.battle_control.controllers.equipment_ctrl.ABILITY_ON_COOLDOWN_ACTIVATION_ERROR_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ability_on_cooldown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipment_ctrl.ABILITY_ON_COOLDOWN_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_ability_cooldown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.battle_control.controllers.equipment_ctrl.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_EquipmentsReplayPlayer__callbackID", 
    "_EquipmentsReplayPlayer__callbackTimeID", 
    "_EquipmentsReplayPlayer__percentGetters", 
    "_EquipmentsReplayPlayer__percents", 
    "_EquipmentsReplayPlayer__tick", 
    "_EquipmentsReplayPlayer__tickInSeconds", 
    "_EquipmentsReplayPlayer__timeGetters", 
    "_EquipmentsReplayPlayer__timeLoop", 
    "_EquipmentsReplayPlayer__timeLoopInSeconds", 
    "_EquipmentsReplayPlayer__times", 
    "canActivate", 
    "changeSetting", 
    "changeSettingByTag", 
    "clear", 
    "createItem", 
    "getActivationCode", 
    "setEquipment"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__tickInSeconds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__timeLoop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__timeLoopInSeconds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.changeSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.changeSettingByTag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.createItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, descriptor, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.getActivationCode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.setEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipment_ctrl.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipment_ctrl.RECON_ABILITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

smn_recon_ability

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipment_ctrl.STAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ACTIVATING", 
    "DEACTIVATING", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.EQUIPMENT_STAGES", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipment_ctrl.StoryModeEquipmentsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_doChangeSetting"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipment_ctrl.StoryModeEquipmentsController._doChangeSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipment_ctrl.StoryModeEquipmentsController"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipment_ctrl.StoryModeReplayEquipmentsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer", 
    "story_mode.gui.battle_control.controllers.equipment_ctrl.StoryModeEquipmentsController"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipment_ctrl.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipment_ctrl.Tuple

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipment_ctrl.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipment_ctrl.Tuple"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipment_ctrl.register

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

## Relationships

- story_mode.gui.battle_control.controllers.equipment_ctrl - **IMPORTS** -> gui.battle_control.controllers.consumables.equipment_ctrl (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.equipment_ctrl.STAGES - **INHERITS** -> constants.EQUIPMENT_STAGES (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipment_ctrl.STAGES - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipment_ctrl.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipment_ctrl.Tuple - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipment_ctrl.Tuple._gorg (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__timeLoopInSeconds (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__tick (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.clear (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.changeSetting (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.createItem (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.setEquipment (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__timeLoop (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.getActivationCode (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.changeSettingByTag (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.canActivate (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__tickInSeconds (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipment_ctrl.StoryModeEquipmentsController - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipment_ctrl.StoryModeEquipmentsController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipment_ctrl.StoryModeEquipmentsController._doChangeSetting (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipment_ctrl.StoryModeReplayEquipmentsController - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipment_ctrl.StoryModeReplayEquipmentsController - **INHERITS** -> story_mode.gui.battle_control.controllers.equipment_ctrl.StoryModeEquipmentsController (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipment_ctrl - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.equipment_ctrl - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)