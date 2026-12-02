# story_mode.gui.battle_control.controllers.repository

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/story_mode.gui.battle_control.controllers.repository
- **Objects:** 37
- **Updated:** 2026-12-02 11:22:53

## Objects

### story_mode.gui.battle_control.controllers.repository

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/battle_control/controllers/repository.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AppearanceCacheController", 
    "EpicShotsResultSoundsController", 
    "OnboardingRepository", 
    "OverrideSettingsController", 
    "SharedControllersRepository", 
    "StoryModeBattleMessagesController", 
    "StoryModeBattleMessagesPlayer", 
    "StoryModeRepository", 
    "StoryModeSharedRepository", 
    "_ControllersRepository", 
    "absolute_import", 
    "battle_hints_ctrl", 
    "debug_ctrl", 
    "vse_hud_settings_ctrl"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.repository.AppearanceCacheController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "updateSpawnList"
  ], 
  "bases": [
    "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Entities and Components, Equipment and Consumables

### story_mode.gui.battle_control.controllers.repository.AppearanceCacheController.updateSpawnList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spawnListData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.AppearanceCacheController"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Entities and Components, Equipment and Consumables

### story_mode.gui.battle_control.controllers.repository.EpicShotsResultSoundsController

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

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.battle_control.controllers.repository.EpicShotsResultSoundsController.getDestructibleHitResultSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.EpicShotsResultSoundsController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.battle_control.controllers.repository.OnboardingRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "story_mode.gui.battle_control.controllers.repository.StoryModeRepository"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.repository.OnboardingRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.OnboardingRepository"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.repository.OverrideSettingsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_OVERRIDE_SETTINGS_PATH", 
    "_OverrideSettingsController__onSettingsReady", 
    "_data", 
    "defaultTab", 
    "disabledTabs", 
    "getControllerID", 
    "settingsCache", 
    "settingsCore", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IOverrideSettingsController"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.repository.OverrideSettingsController._OverrideSettingsController__onSettingsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.OverrideSettingsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.repository.OverrideSettingsController.defaultTab

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_control.controllers.repository.OverrideSettingsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.repository.OverrideSettingsController.disabledTabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_control.controllers.repository.OverrideSettingsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.repository.OverrideSettingsController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.OverrideSettingsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.repository.OverrideSettingsController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.OverrideSettingsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.repository.OverrideSettingsController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.OverrideSettingsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.repository.SharedControllersRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "create", 
    "getAreaMarkersController", 
    "getArenaBorderController", 
    "getChatCommandsController", 
    "getMessagesController", 
    "getOptionalDevicesController"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories._ControllersRepository"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.repository.SharedControllersRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.SharedControllersRepository"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.repository.SharedControllersRepository.getAreaMarkersController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.SharedControllersRepository"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.repository.SharedControllersRepository.getArenaBorderController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.SharedControllersRepository"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.repository.SharedControllersRepository.getChatCommandsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup, feedback, ammo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.SharedControllersRepository"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.repository.SharedControllersRepository.getMessagesController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.SharedControllersRepository"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.repository.SharedControllersRepository.getOptionalDevicesController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.SharedControllersRepository"
}

**Additional Topics:** Equipment and Consumables

### story_mode.gui.battle_control.controllers.repository.StoryModeBattleMessagesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "showDestructibleEntityDestroyedMessage"
  ], 
  "bases": [
    "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.repository.StoryModeBattleMessagesController.showDestructibleEntityDestroyedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar, destructibleID, attackerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.StoryModeBattleMessagesController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, BigWorld Engine, Damage and Destruction

### story_mode.gui.battle_control.controllers.repository.StoryModeBattleMessagesPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "showDestructibleEntityDestroyedMessage"
  ], 
  "bases": [
    "gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.repository.StoryModeBattleMessagesPlayer.showDestructibleEntityDestroyedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar, destructibleID, attackerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.StoryModeBattleMessagesPlayer"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, BigWorld Engine, Damage and Destruction

### story_mode.gui.battle_control.controllers.repository.StoryModeRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories._ControllersRepository"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.repository.StoryModeRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.StoryModeRepository"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.repository.StoryModeSharedRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getMessagesController"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.SharedControllersRepository"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.repository.StoryModeSharedRepository.getMessagesController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.repository.StoryModeSharedRepository"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.repository._ControllersRepository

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

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.repository._ControllersRepository.addArenaController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.repository._ControllersRepository"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.repository._ControllersRepository.addArenaViewController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.repository._ControllersRepository"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.battle_control.controllers.repository._ControllersRepository.addController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.repository._ControllersRepository"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.repository._ControllersRepository.addViewController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.repository._ControllersRepository"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.battle_control.controllers.repository._ControllersRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.repository._ControllersRepository"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.repository._ControllersRepository.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.repository._ControllersRepository"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Entities and Components, Equipment and Consumables

### story_mode.gui.battle_control.controllers.repository._ControllersRepository.getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.repository._ControllersRepository"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- story_mode.gui.battle_control.controllers.repository.AppearanceCacheController - **INHERITS** -> gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.repository.AppearanceCacheController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.repository.AppearanceCacheController.updateSpawnList (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.StoryModeBattleMessagesController - **INHERITS** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesController (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.repository.StoryModeBattleMessagesController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.repository.StoryModeBattleMessagesController.showDestructibleEntityDestroyedMessage (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.SharedControllersRepository - **INHERITS** -> gui.battle_control.controllers.repositories._ControllersRepository (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.repository.SharedControllersRepository - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.repository.SharedControllersRepository.getOptionalDevicesController (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.SharedControllersRepository - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.repository.SharedControllersRepository.getChatCommandsController (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.SharedControllersRepository - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.repository.SharedControllersRepository.create (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.SharedControllersRepository - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.repository.SharedControllersRepository.getArenaBorderController (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.SharedControllersRepository - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.repository.SharedControllersRepository.getAreaMarkersController (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.SharedControllersRepository - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.repository.SharedControllersRepository.getMessagesController (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.battle_hints.controller (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.repository._ControllersRepository - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleControllersRepository (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.repository._ControllersRepository - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.repository._ControllersRepository.addArenaViewController (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository._ControllersRepository - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.repository._ControllersRepository.addArenaController (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository._ControllersRepository - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.repository._ControllersRepository.create (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository._ControllersRepository - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.repository._ControllersRepository.addViewController (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository._ControllersRepository - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.repository._ControllersRepository.destroy (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository._ControllersRepository - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.repository._ControllersRepository.addController (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository._ControllersRepository - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.repository._ControllersRepository.getController (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.repository.StoryModeSharedRepository - **INHERITS** -> gui.battle_control.controllers.repositories.SharedControllersRepository (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.repository.StoryModeSharedRepository - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.repository.StoryModeSharedRepository.getMessagesController (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.debug_ctrl (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.repository.StoryModeRepository - **INHERITS** -> gui.battle_control.controllers.repositories._ControllersRepository (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.repository.StoryModeRepository - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.repository.StoryModeRepository.create (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.OverrideSettingsController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IOverrideSettingsController (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.repository.OverrideSettingsController - **DECLARES_PROPERTY** -> story_mode.gui.battle_control.controllers.repository.OverrideSettingsController.disabledTabs (Runtime property descriptor)
- story_mode.gui.battle_control.controllers.repository.OverrideSettingsController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.repository.OverrideSettingsController._OverrideSettingsController__onSettingsReady (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.OverrideSettingsController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.repository.OverrideSettingsController.stopControl (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.OverrideSettingsController - **DECLARES_PROPERTY** -> story_mode.gui.battle_control.controllers.repository.OverrideSettingsController.defaultTab (Runtime property descriptor)
- story_mode.gui.battle_control.controllers.repository.OverrideSettingsController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.repository.OverrideSettingsController.startControl (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.OverrideSettingsController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.repository.OverrideSettingsController.getControllerID (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.EpicShotsResultSoundsController - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.repository.EpicShotsResultSoundsController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.repository.EpicShotsResultSoundsController.getDestructibleHitResultSound (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.StoryModeBattleMessagesPlayer - **INHERITS** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.repository.StoryModeBattleMessagesPlayer - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.repository.StoryModeBattleMessagesPlayer.showDestructibleEntityDestroyedMessage (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.repository.OnboardingRepository - **INHERITS** -> story_mode.gui.battle_control.controllers.repository.StoryModeRepository (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.repository.OnboardingRepository - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.repository.OnboardingRepository.create (Runtime class dictionary)