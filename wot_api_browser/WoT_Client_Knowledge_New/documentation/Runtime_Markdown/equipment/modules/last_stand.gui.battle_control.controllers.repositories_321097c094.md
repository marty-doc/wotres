# last_stand.gui.battle_control.controllers.repositories

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.battle_control.controllers.repositories
- **Objects:** 46
- **Updated:** 2026-12-02 11:20:28

## Objects

### last_stand.gui.battle_control.controllers.repositories

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/battle_control/controllers/repositories.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ControllersRepositoryByBonuses", 
    "ILSController", 
    "LSChatCommandsController", 
    "LastStandControllerRepository", 
    "LastStandSharedControllersRepository", 
    "SharedControllersRepository", 
    "ShotsResultSoundController", 
    "absolute_import", 
    "appearance_cache_ctrl", 
    "battle_field_ctrl", 
    "battle_gui_controller", 
    "battle_hints_ctrl", 
    "debug_ctrl", 
    "default_maps_ctrl", 
    "dependency", 
    "perk_ctrl", 
    "personal_death_zones_gui_ctrl", 
    "team_bases_ctrl", 
    "typing", 
    "voip_ctrl"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.repositories.ILSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.repositories.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Resources and Configuration

### last_stand.gui.battle_control.controllers.repositories.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.repositories.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.repositories.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Resources and Configuration

### last_stand.gui.battle_control.controllers.repositories.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### last_stand.gui.battle_control.controllers.repositories.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.repositories.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.repositories.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.repositories.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### last_stand.gui.battle_control.controllers.repositories.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### last_stand.gui.battle_control.controllers.repositories.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### last_stand.gui.battle_control.controllers.repositories.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.repositories.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.repositories.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.repositories.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.repositories.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.repositories.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### last_stand.gui.battle_control.controllers.repositories.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### last_stand.gui.battle_control.controllers.repositories.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### last_stand.gui.battle_control.controllers.repositories.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.repositories.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ILSController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.repositories.LSChatCommandsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_lsCtrl", 
    "handleContexChatCommand"
  ], 
  "bases": [
    "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.repositories.LSChatCommandsController.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.LSChatCommandsController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.repositories.LastStandControllerRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_lsCtrl", 
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.repositories.LastStandControllerRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.LastStandControllerRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.repositories.LastStandSharedControllersRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getChatCommandsController"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.SharedControllersRepository"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.repositories.LastStandSharedControllersRepository.getChatCommandsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup, feedback, ammo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.LastStandSharedControllersRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository.getAreaMarkersController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Battle Interface and HUD

### last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository.getArenaBorderController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository.getChatCommandsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup, feedback, ammo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository.getMessagesController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository.getOptionalDevicesController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository"
}

### last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ENEMY_AND_CHASSIS_DAMAGED_BY_PROJECTILE", 
    "ENEMY_AND_GUN_DAMAGED_BY_PROJECTILE", 
    "ENEMY_DAMAGED_BY_DIRECT_EXPLOSION", 
    "ENEMY_DAMAGED_BY_NEAR_EXPLOSION", 
    "ENEMY_DAMAGED_BY_NOT_PIERCING", 
    "ENEMY_DAMAGED_BY_PROJECTILE", 
    "ENEMY_NOT_DAMAGED_AND_NOT_PIERCED", 
    "ENEMY_NOT_DAMAGED_ATTEMPT", 
    "ENEMY_NOT_DAMAGED_ATTEMPT_AND_CHASSIS_DAMAGED", 
    "ENEMY_NOT_DAMAGED_ATTEMPT_AND_GUN_DAMAGED", 
    "ENEMY_NOT_DAMAGED_BY_NEAR_EXPLOSION", 
    "ENEMY_NOT_DAMAGED_NO_ATTEMPT", 
    "ENEMY_NOT_DAMAGED_NO_ATTEMPT_AND_CHASSIS_DAMAGED", 
    "ENEMY_NOT_DAMAGED_NO_ATTEMPT_AND_GUN_DAMAGED", 
    "ENEMY_RICOCHET", 
    "_ARMOR_SCREEN_FLAGS", 
    "_DEFAULT_EVENT_PREFIX", 
    "_FREQUENT_EVENT_PREFIX", 
    "_SHOT_RESULT_SOUND_PRIORITIES", 
    "_ShotsResultSoundController__invalidateCurrentVehicle", 
    "_ShotsResultSoundController__sessionProvider", 
    "getBestShotResultSound", 
    "getBestSoundEventName", 
    "getControllerID", 
    "getVehicleHitResultSound", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "skeletons.gui.sounds.IShotsResultSoundController"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController._ShotsResultSoundController__invalidateCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController.getBestShotResultSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currBest, newSoundName, otherData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Entities and Components

### last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController.getBestSoundEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bestSound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Events and Handlers

### last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController.getVehicleHitResultSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enemyVehID, hitFlags, enemiesHitCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

## Relationships

- last_stand.gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.battle_field_ctrl (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.repositories.LastStandControllerRepository - **INHERITS** -> gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.repositories.LastStandControllerRepository - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.LastStandControllerRepository.create (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.team_bases_ctrl (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.personal_death_zones_gui_ctrl (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.repositories.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.repositories.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.repositories.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.repositories.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.LastStandSharedControllersRepository - **INHERITS** -> gui.battle_control.controllers.repositories.SharedControllersRepository (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.repositories.LastStandSharedControllersRepository - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.LastStandSharedControllersRepository.getChatCommandsController (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.perk_ctrl (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses - **INHERITS** -> gui.battle_control.controllers.repositories._ControllersRepository (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses.create (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.LSChatCommandsController - **INHERITS** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.repositories.LSChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.LSChatCommandsController.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository - **INHERITS** -> gui.battle_control.controllers.repositories._ControllersRepository (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository.getOptionalDevicesController (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository.getChatCommandsController (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository.create (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository.getArenaBorderController (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository.getAreaMarkersController (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.SharedControllersRepository.getMessagesController (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController - **INHERITS** -> skeletons.gui.sounds.IShotsResultSoundController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController.stopControl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController.getBestShotResultSound (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController.getBestSoundEventName (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController._ShotsResultSoundController__invalidateCurrentVehicle (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController.startControl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController.getControllerID (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.repositories.ShotsResultSoundController.getVehicleHitResultSound (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.debug_ctrl (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.battle_hints.controller (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.repositories - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.repositories - **IMPORTS** -> last_stand.gui.battle_control.controllers.appearance_cache_ctrl (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.repositories - **IMPORTS** -> last_stand.gui.battle_control.controllers.battle_gui_controller (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.repositories - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.repositories - **IMPORTS** -> last_stand.gui.battle_control.controllers.voip_ctrl (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.default_maps_ctrl (Runtime module namespace reference)