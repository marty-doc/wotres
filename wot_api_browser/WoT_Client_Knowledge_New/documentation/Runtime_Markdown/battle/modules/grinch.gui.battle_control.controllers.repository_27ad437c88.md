# grinch.gui.battle_control.controllers.repository

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/grinch.gui.battle_control.controllers.repository
- **Objects:** 67
- **Updated:** 2026-12-02 11:00:22

## Objects

### grinch.gui.battle_control.controllers.repository

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/battle_control/controllers/repository.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "ArmorFlashlightBattleController", 
    "AutoShootControllerFactory", 
    "ControllersRepositoryByBonuses", 
    "EventAppearanceCacheController", 
    "GrinchBattleControllerRepository", 
    "GrinchIngameHelpController", 
    "GrinchSharedControllerRepository", 
    "GrinchSoundBattleController", 
    "OverrideSettingsController", 
    "SharedControllersRepository", 
    "absolute_import", 
    "aiming_sounds_ctrl", 
    "anonymizer_fakes_ctrl", 
    "arena_border_ctrl", 
    "arena_load_ctrl", 
    "avatar_stats_ctrl", 
    "battle_field_ctrl", 
    "battle_hints_ctrl", 
    "battle_spam_ctrl", 
    "callout_ctrl", 
    "chat_cmd_ctrl", 
    "consumables", 
    "deathzones_ctrl", 
    "debug_ctrl", 
    "default_maps_ctrl", 
    "drr_scale_ctrl", 
    "feedback_adaptor", 
    "game_messages_ctrl", 
    "game_restrictions_msgs_ctrl", 
    "hit_direction_ctrl", 
    "kill_cam_ctrl", 
    "map_zones_ctrl", 
    "period_ctrl", 
    "perk_ctrl", 
    "personal_efficiency_ctrl", 
    "prebattle_setups_ctrl", 
    "quest_progress_ctrl", 
    "spectator_ctrl", 
    "spotting_indicators_ctrl", 
    "team_bases_ctrl", 
    "typing", 
    "vehicle_state_ctrl", 
    "view_points_ctrl"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_ArmorFlashlightBattleController__updateArmorFlashlightSingletonVisibility", 
    "_hide", 
    "_onArenaVehicleKilled", 
    "_onCrosshairViewChanged", 
    "_onSettingsChanged", 
    "_resolveTargetTank", 
    "_setSettings", 
    "_setShootingParams", 
    "_startFlashlight", 
    "_stopFlashlight", 
    "_subscribeToBattleSessionEvents", 
    "_unsubscribeFromBattleSessionEvents", 
    "_updateVisibilityState", 
    "addHideReason", 
    "clientMarkerDataProvider", 
    "getControllerID", 
    "gunMarkersFlags", 
    "removeHideReason", 
    "serverMarkerDataProvider", 
    "sessionProvider", 
    "settingsCore", 
    "spaceLoadCompleted", 
    "stopControl", 
    "toggle", 
    "zoomFactor"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.armor_flashlight.interfaces.IArmorFlashlightBattleController"
  ]
}

**Additional Topics:** User Interface, Armor and Protection, Entities and Components, Equipment and Consumables

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._ArmorFlashlightBattleController__updateArmorFlashlightSingletonVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

**Additional Topics:** User Interface, Armor and Protection, Detection and Visibility, Entities and Components

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

**Additional Topics:** User Interface, Armor and Protection, Entities and Components, Equipment and Consumables

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._onArenaVehicleKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

**Additional Topics:** User Interface

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._onCrosshairViewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

**Additional Topics:** User Interface

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

**Additional Topics:** User Interface, Armor and Protection, Entities and Components, Equipment and Consumables

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._resolveTargetTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appearing)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

**Additional Topics:** User Interface, Armor and Protection, Entities and Components, Equipment and Consumables

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

**Additional Topics:** User Interface, Armor and Protection, Entities and Components, Equipment and Consumables

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._setShootingParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitPoint, direction, gunAimingCircleSize)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

**Additional Topics:** User Interface, Armor and Protection, Entities and Components, Equipment and Consumables

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._startFlashlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

**Additional Topics:** User Interface, Armor and Protection, Entities and Components, Equipment and Consumables

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._stopFlashlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

**Additional Topics:** User Interface, Armor and Protection, Entities and Components, Equipment and Consumables

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._subscribeToBattleSessionEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

**Additional Topics:** Events and Handlers, User Interface, Armor and Protection, Entities and Components

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._unsubscribeFromBattleSessionEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

**Additional Topics:** Events and Handlers, User Interface, Armor and Protection, Entities and Components

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._updateVisibilityState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerType, gunMarkerState, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

**Additional Topics:** User Interface, Armor and Protection, Detection and Visibility, Entities and Components

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController.addHideReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

**Additional Topics:** User Interface, Armor and Protection, Entities and Components, Equipment and Consumables

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

**Additional Topics:** User Interface, Armor and Protection, Entities and Components, Equipment and Consumables

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController.removeHideReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

**Additional Topics:** User Interface, Armor and Protection, Entities and Components, Equipment and Consumables

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController.spaceLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

**Additional Topics:** User Interface, Armor and Protection, Entities and Components, Equipment and Consumables

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

**Additional Topics:** User Interface, Armor and Protection, Entities and Components, Equipment and Consumables

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController.toggle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

**Additional Topics:** User Interface, Armor and Protection, Entities and Components, Equipment and Consumables

### grinch.gui.battle_control.controllers.repository.AutoShootControllerFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_AUTO_SHOOT_CONTROLLERS_MAP", 
    "createAutoShootController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.repository.AutoShootControllerFactory.createAutoShootController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.AutoShootControllerFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.repository.ControllersRepositoryByBonuses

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.repository.ControllersRepositoryByBonuses.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ControllersRepositoryByBonuses"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_addListeners", 
    "_removeListeners", 
    "_updateSpawnList", 
    "collectPrerequisitesForEventBattle", 
    "startControl", 
    "stopControl", 
    "updateSpawnList"
  ], 
  "bases": [
    "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
  ]
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController"
}

**Additional Topics:** Events and Handlers, Vehicle Customization, Entities and Components, Equipment and Consumables

### grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController"
}

**Additional Topics:** Events and Handlers, Vehicle Customization, Entities and Components, Equipment and Consumables

### grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController._updateSpawnList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spawnListData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController.collectPrerequisitesForEventBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (typeDescriptor, outfit, spaceID, isTurretDetached, damageState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Entities and Components, Equipment and Consumables

### grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController.updateSpawnList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.gui.battle_control.controllers.repository.GrinchBattleControllerRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.repository.GrinchBattleControllerRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.GrinchBattleControllerRepository"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_GrinchIngameHelpController__appLoader", 
    "_GrinchIngameHelpController__closeHelpWindow", 
    "_GrinchIngameHelpController__handleKeyUpEvent", 
    "_GrinchIngameHelpController__openHelpWindow", 
    "_GrinchIngameHelpController__window", 
    "canShow", 
    "getControllerID", 
    "showIngameHelp", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController._GrinchIngameHelpController__closeHelpWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController._GrinchIngameHelpController__handleKeyUpEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController._GrinchIngameHelpController__openHelpWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController.canShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController.showIngameHelp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.repository.GrinchSharedControllerRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "create", 
    "getAreaMarkersController"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.SharedControllersRepository"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.repository.GrinchSharedControllerRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.GrinchSharedControllerRepository"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.repository.GrinchSharedControllerRepository.getAreaMarkersController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.GrinchSharedControllerRepository"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### grinch.gui.battle_control.controllers.repository.GrinchSoundBattleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getControllerID", 
    "getVehicleHitResultSound"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.repository.GrinchSoundBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.GrinchSoundBattleController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.repository.GrinchSoundBattleController.getVehicleHitResultSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enemyVehID, hitFlags, enemiesHitCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.GrinchSoundBattleController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.repository.OverrideSettingsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_OVERRIDE_SETTINGS_PATH", 
    "_OverrideSettingsController__isOverridden", 
    "_OverrideSettingsController__isSettingsReady", 
    "_OverrideSettingsController__onSettingsChanged", 
    "_OverrideSettingsController__setOverrides", 
    "_OverrideSettingsController__settingsCache", 
    "_OverrideSettingsController__settingsCore", 
    "_OverrideSettingsController__unsubscribe", 
    "_data", 
    "defaultTab", 
    "disabledTabs", 
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IOverrideSettingsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.repository.OverrideSettingsController._OverrideSettingsController__isSettingsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.OverrideSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.repository.OverrideSettingsController._OverrideSettingsController__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.OverrideSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.repository.OverrideSettingsController._OverrideSettingsController__setOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.OverrideSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.repository.OverrideSettingsController._OverrideSettingsController__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.OverrideSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.battle_control.controllers.repository.OverrideSettingsController.defaultTab

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.repository.OverrideSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.repository.OverrideSettingsController.disabledTabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.repository.OverrideSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.repository.OverrideSettingsController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.OverrideSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.repository.OverrideSettingsController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.OverrideSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.repository.OverrideSettingsController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.OverrideSettingsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.battle_control.controllers.repository.SharedControllersRepository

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.repository.SharedControllersRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.SharedControllersRepository"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.repository.SharedControllersRepository.getAreaMarkersController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.SharedControllersRepository"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### grinch.gui.battle_control.controllers.repository.SharedControllersRepository.getArenaBorderController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.SharedControllersRepository"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.repository.SharedControllersRepository.getChatCommandsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup, feedback, ammo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.SharedControllersRepository"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### grinch.gui.battle_control.controllers.repository.SharedControllersRepository.getMessagesController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.SharedControllersRepository"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.repository.SharedControllersRepository.getOptionalDevicesController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.repository.SharedControllersRepository"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.feedback_adaptor (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.battle_field_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.aiming_sounds_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.debug_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.perk_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.spam_protection.battle_spam_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.period_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.consumables (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.chat_cmd_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository.GrinchBattleControllerRepository - **INHERITS** -> gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses (Runtime class __bases__)
- grinch.gui.battle_control.controllers.repository.GrinchBattleControllerRepository - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.GrinchBattleControllerRepository.create (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.drr_scale_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.map_zones_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository.OverrideSettingsController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IOverrideSettingsController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.repository.OverrideSettingsController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.OverrideSettingsController._OverrideSettingsController__setOverrides (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.OverrideSettingsController - **DECLARES_PROPERTY** -> grinch.gui.battle_control.controllers.repository.OverrideSettingsController.defaultTab (Runtime property descriptor)
- grinch.gui.battle_control.controllers.repository.OverrideSettingsController - **DECLARES_PROPERTY** -> grinch.gui.battle_control.controllers.repository.OverrideSettingsController.disabledTabs (Runtime property descriptor)
- grinch.gui.battle_control.controllers.repository.OverrideSettingsController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.OverrideSettingsController._OverrideSettingsController__unsubscribe (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.OverrideSettingsController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.OverrideSettingsController._OverrideSettingsController__onSettingsChanged (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.OverrideSettingsController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.OverrideSettingsController.stopControl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.OverrideSettingsController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.OverrideSettingsController._OverrideSettingsController__isSettingsReady (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.OverrideSettingsController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.OverrideSettingsController.startControl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.OverrideSettingsController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.OverrideSettingsController.getControllerID (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController - **INHERITS** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController.updateSpawnList (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController._updateSpawnList (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController._removeListeners (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController._addListeners (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController.stopControl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController.startControl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController.collectPrerequisitesForEventBattle (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.arena_border_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.kill_cam_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.battle_hints.controller (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.team_bases_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> grinch.gui.battle_control.controllers.callout_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.hit_direction_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.game_restrictions_msgs_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.avatar_stats_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository.SharedControllersRepository - **INHERITS** -> gui.battle_control.controllers.repositories._ControllersRepository (Runtime class __bases__)
- grinch.gui.battle_control.controllers.repository.SharedControllersRepository - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.SharedControllersRepository.getOptionalDevicesController (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.SharedControllersRepository - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.SharedControllersRepository.getChatCommandsController (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.SharedControllersRepository - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.SharedControllersRepository.create (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.SharedControllersRepository - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.SharedControllersRepository.getArenaBorderController (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.SharedControllersRepository - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.SharedControllersRepository.getAreaMarkersController (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.SharedControllersRepository - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.SharedControllersRepository.getMessagesController (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.prebattle_setups_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.vehicle_state_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository.GrinchSharedControllerRepository - **INHERITS** -> gui.battle_control.controllers.repositories.SharedControllersRepository (Runtime class __bases__)
- grinch.gui.battle_control.controllers.repository.GrinchSharedControllerRepository - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.GrinchSharedControllerRepository.getAreaMarkersController (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.GrinchSharedControllerRepository - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.GrinchSharedControllerRepository.create (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.arena_load_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.default_maps_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController - **INHERITS** -> gui.armor_flashlight.interfaces.IArmorFlashlightBattleController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController.addHideReason (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._ArmorFlashlightBattleController__updateArmorFlashlightSingletonVisibility (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController.spaceLoadCompleted (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._onSettingsChanged (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController.removeHideReason (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._onArenaVehicleKilled (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._updateVisibilityState (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController.toggle (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController.stopControl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._setShootingParams (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._resolveTargetTank (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._unsubscribeFromBattleSessionEvents (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._startFlashlight (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._hide (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._stopFlashlight (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController.getControllerID (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._setSettings (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._subscribeToBattleSessionEvents (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._onCrosshairViewChanged (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.spectator_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository.ControllersRepositoryByBonuses - **INHERITS** -> gui.battle_control.controllers.repositories._ControllersRepository (Runtime class __bases__)
- grinch.gui.battle_control.controllers.repository.ControllersRepositoryByBonuses - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.ControllersRepositoryByBonuses.create (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.game_messages_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.anonymizer_fakes_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.view_points_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.spotting_indicators_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository.GrinchSoundBattleController - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.repository.GrinchSoundBattleController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.GrinchSoundBattleController.getControllerID (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.GrinchSoundBattleController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.GrinchSoundBattleController.getVehicleHitResultSound (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController.canShow (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController.showIngameHelp (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController._GrinchIngameHelpController__openHelpWindow (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController.getControllerID (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController._GrinchIngameHelpController__handleKeyUpEvent (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController.startControl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController._GrinchIngameHelpController__closeHelpWindow (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController.stopControl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.personal_efficiency_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository.AutoShootControllerFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.battle_control.controllers.repository.AutoShootControllerFactory - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.repository.AutoShootControllerFactory.createAutoShootController (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository - **IMPORTS** -> gui.battle_control.controllers.deathzones_ctrl (Runtime module namespace reference)