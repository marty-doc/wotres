# story_mode.gui.battle_control.controllers.equipments_items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/story_mode.gui.battle_control.controllers.equipments_items
- **Objects:** 103
- **Updated:** 2026-12-02 11:22:53

## Objects

### story_mode.gui.battle_control.controllers.equipments_items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "ABILITY_ON_COOLDOWN_ACTIVATION_ERROR_KEY", 
    "ANIMATION_TYPES", 
    "AbilityItem", 
    "AbilityReplayItem", 
    "BigWorld", 
    "CGF", 
    "CTRL_MODE_NAME", 
    "DISTRACTION_ABILITY", 
    "DISTRACTION_ABILITY_ACTIVATE_SOUND", 
    "DISTRACTION_ABILITY_CANCEL_SOUND", 
    "DISTRACTION_ABILITY_SET_SOUND", 
    "DistractionAbilityItem", 
    "IAppLoader", 
    "List", 
    "MapCaseMode", 
    "Math", 
    "RECON_ABILITY", 
    "RECON_ABILITY_ACTIVATE_SOUND", 
    "RECON_ABILITY_CANCEL_SOUND", 
    "RECON_ABILITY_DEACTIVATE_SOUND", 
    "RECON_ABILITY_ENGINE_START_SOUND", 
    "RECON_ABILITY_ENGINE_STOP_SOUND", 
    "RECON_ABILITY_SET_SOUND", 
    "ReconAbilityItem", 
    "SCC_AIRSTRIKE_ABILITY", 
    "SCC_AIRSTRIKE_ABILITY_HARD", 
    "SMN_ARCADE_ARTILLERY_ACTIVATE_SOUND", 
    "SMN_ARCADE_ARTILLERY_DEACTIVATE_SOUND", 
    "SMN_ARCADE_ARTILLERY_DESTROYER_SOUND", 
    "SMN_ARCADE_ARTILLERY_SET_SOUND", 
    "SMN_ARCADE_ARTILLERY_STATE_GROUP", 
    "SMN_ARCADE_ARTILLERY_STATE_IN", 
    "SMN_ARCADE_ARTILLERY_STATE_OUT", 
    "SMReconAbilityEntityComponent", 
    "SMStrategicAbilityItem", 
    "SMStrategicMapCaseControlMode", 
    "STAGES", 
    "SccAirstrikeAbilityItem", 
    "SccReplayAirstrikeAbilityItem", 
    "SoundGroups", 
    "StoryModeArcadeMinefieldControlMode", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "_EQUIPMENT_STAGE_DESTROYER_SHOOTING", 
    "_SMN_ARCADE_ARTILLERY_DESTROYER_ITEMS", 
    "_SMN_ARCADE_ARTILLERY_ITEMS", 
    "_SmnArcadeArtilleryBaseItem", 
    "_SmnArcadeArtilleryDestroyerItem", 
    "_SmnArcadeArtilleryItem", 
    "_SmnRefillEquipmentItem", 
    "_SmnReplayArcadeArtilleryDestroyerItem", 
    "_SmnReplayArcadeArtilleryItem", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "equipment_ctrl", 
    "math", 
    "partial", 
    "register", 
    "registerEquipmentItem", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.ABILITY_ON_COOLDOWN_ACTIVATION_ERROR_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ability_on_cooldown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.ANIMATION_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CENTER_COUNTER", 
    "DARK_COLOR_TRANSFORM", 
    "FILL_PARTIALLY", 
    "GREEN_GLOW_HIDE", 
    "GREEN_GLOW_SHOW", 
    "MOVE_GREEN_BAR_DOWN", 
    "MOVE_GREEN_BAR_UP", 
    "MOVE_ORANGE_BAR_DOWN", 
    "MOVE_ORANGE_BAR_UP", 
    "NONE", 
    "SHOW_COUNTER_GREEN", 
    "SHOW_COUNTER_ORANGE", 
    "TIMER_INVISIBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Animation, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.AbilityItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_playSoundAndChangeState", 
    "canActivate", 
    "getAimingControlMode", 
    "getTimeRemaining"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem", 
    "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.AbilityItem._playSoundAndChangeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sound, final)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.AbilityItem"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.AbilityItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.AbilityItem"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.AbilityItem.getAimingControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.AbilityItem"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.AbilityItem.getTimeRemaining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.AbilityItem"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.AbilityReplayItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getAimingControlMode"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.AbilityReplayItem.getAimingControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.AbilityReplayItem"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.CTRL_MODE_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.DISTRACTION_ABILITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

smn_distraction_ability

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.DISTRACTION_ABILITY_ACTIVATE_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_ability_distraction_activate

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.DISTRACTION_ABILITY_CANCEL_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_ability_distraction_cancel

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.DISTRACTION_ABILITY_SET_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_ability_distraction_set

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.DistractionAbilityItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_PREFAB_URL", 
    "update"
  ], 
  "bases": [
    "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.DistractionAbilityItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.DistractionAbilityItem"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Damage and Destruction

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Damage and Destruction

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Crew and Skills

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, BigWorld Engine

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Crew and Skills

### story_mode.gui.battle_control.controllers.equipments_items.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.List"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.RECON_ABILITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

smn_recon_ability

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.RECON_ABILITY_ACTIVATE_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_ability_recon_activate

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.RECON_ABILITY_CANCEL_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_ability_recon_cancel

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.RECON_ABILITY_DEACTIVATE_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_ability_recon_reset

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.RECON_ABILITY_ENGINE_START_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_ability_recon_engine_start

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.RECON_ABILITY_ENGINE_STOP_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_ability_recon_engine_stop

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.RECON_ABILITY_SET_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_ability_recon_set

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_PREFAB_URL", 
    "_activateMapCase", 
    "_changeControlMode", 
    "_onSMReconEntityCreated", 
    "_turnOffMapCase", 
    "appLoader", 
    "becomeReady", 
    "canDeactivate", 
    "clear", 
    "getAnimationType", 
    "isInCooldown", 
    "isInPreparing", 
    "update", 
    "updateMapCase"
  ], 
  "bases": [
    "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem._activateMapCase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem._changeControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (mode, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem._onSMReconEntityCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, BigWorld Engine

### story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem._turnOffMapCase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.becomeReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.canDeactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.getAnimationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem"
}

**Additional Topics:** Animation, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.isInCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.isInPreparing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.updateMapCase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.SCC_AIRSTRIKE_ABILITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_scc_airstrike

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.SCC_AIRSTRIKE_ABILITY_HARD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_scc_airstrike_hard

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.SMN_ARCADE_ARTILLERY_ACTIVATE_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_dday_ability_active

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Battle Modes and Scenarios

### story_mode.gui.battle_control.controllers.equipments_items.SMN_ARCADE_ARTILLERY_DEACTIVATE_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_dday_ability_deactive

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Battle Modes and Scenarios

### story_mode.gui.battle_control.controllers.equipments_items.SMN_ARCADE_ARTILLERY_DESTROYER_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

eb_ability_inspiration_apply

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Battle Modes and Scenarios

### story_mode.gui.battle_control.controllers.equipments_items.SMN_ARCADE_ARTILLERY_SET_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_dday_ability_set

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Battle Modes and Scenarios

### story_mode.gui.battle_control.controllers.equipments_items.SMN_ARCADE_ARTILLERY_STATE_GROUP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

STATE_BR_death_zone_red

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.SMN_ARCADE_ARTILLERY_STATE_IN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

STATE_BR_death_zone_red_in

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.SMN_ARCADE_ARTILLERY_STATE_OUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

STATE_BR_death_zone_red_out

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.SMReconAbilityEntityComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onSMReconAbilitySpottedVehicles", 
    "onSMReconEntityCreated", 
    "set_spottedVehiclesIDs"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.SMReconAbilityEntityComponent.onSMReconAbilitySpottedVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.SMReconAbilityEntityComponent"
}

**Additional Topics:** Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.SMReconAbilityEntityComponent.onSMReconEntityCreated

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.SMReconAbilityEntityComponent"
}

**Additional Topics:** Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.SMReconAbilityEntityComponent.set_spottedVehiclesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevValues)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.SMReconAbilityEntityComponent"
}

**Additional Topics:** Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_PREFAB_URL", 
    "_cancelPreviousMode", 
    "_loadPrefab", 
    "_onPrefabLoaded", 
    "_removePrefab", 
    "_updateVisual", 
    "clear", 
    "getAimingControlMode", 
    "updateMapCase"
  ], 
  "bases": [
    "story_mode.gui.battle_control.controllers.equipments_items.AbilityItem"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem._cancelPreviousMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem._loadPrefab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem._onPrefabLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objects, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem._removePrefab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem._updateVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem.getAimingControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem.updateMapCase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.SMStrategicMapCaseControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "MODE_NAME", 
    "_createCamera", 
    "enable"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode.MapCaseControlMode"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.SMStrategicMapCaseControlMode._createCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicMapCaseControlMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Camera and View, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.SMStrategicMapCaseControlMode.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicMapCaseControlMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.STAGES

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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.SccAirstrikeAbilityItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem", 
    "story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.SccReplayAirstrikeAbilityItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem", 
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.StoryModeArcadeMinefieldControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "AvatarInputHandler.MapCaseMode.AracdeMinefieldControleMode"
  ]
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.ViewKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items._EQUIPMENT_STAGE_DESTROYER_SHOOTING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryBaseItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryBaseItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryBaseItem"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryDestroyerItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryBaseItem", 
    "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem"
  ]
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Battle Modes and Scenarios, Damage and Destruction

### story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem", 
    "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem"
  ]
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getAimingControlMode", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem.getAimingControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items._SmnReplayArcadeArtilleryDestroyerItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryBaseItem", 
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArcadeArtilleryItem"
  ]
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Battle Modes and Scenarios, Damage and Destruction

### story_mode.gui.battle_control.controllers.equipments_items._SmnReplayArcadeArtilleryItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem", 
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArcadeArtilleryItem"
  ]
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.battle_control.controllers.equipments_items.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.register

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### story_mode.gui.battle_control.controllers.equipments_items.registerEquipmentItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (equipmentName, itemCls, replayItemCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

## Relationships

- story_mode.gui.battle_control.controllers.equipments_items - **IMPORTS** -> CGF (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.equipments_items.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.SMStrategicMapCaseControlMode - **INHERITS** -> AvatarInputHandler.MapCaseMode.MapCaseControlMode (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.SMStrategicMapCaseControlMode - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.SMStrategicMapCaseControlMode.enable (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.SMStrategicMapCaseControlMode - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.SMStrategicMapCaseControlMode._createCamera (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items._SmnReplayArcadeArtilleryDestroyerItem - **INHERITS** -> story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryBaseItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items._SmnReplayArcadeArtilleryDestroyerItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArcadeArtilleryItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items - **IMPORTS** -> Math (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.equipments_items - **IMPORTS** -> math (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.equipments_items._SmnReplayArcadeArtilleryItem - **INHERITS** -> story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items._SmnReplayArcadeArtilleryItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArcadeArtilleryItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.SccReplayAirstrikeAbilityItem - **INHERITS** -> story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.SccReplayAirstrikeAbilityItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryDestroyerItem - **INHERITS** -> story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryBaseItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryDestroyerItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items - **IMPORTS** -> AvatarInputHandler.MapCaseMode (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.equipments_items - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.equipments_items - **IMPORTS** -> typing (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.equipments_items.AbilityItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.AbilityItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.AbilityItem - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.AbilityItem.getAimingControlMode (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.AbilityItem - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.AbilityItem._playSoundAndChangeState (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.AbilityItem - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.AbilityItem.getTimeRemaining (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.AbilityItem - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.AbilityItem.canActivate (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.equipments_items - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.equipments_items.ANIMATION_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.List - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.List._gorg (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.DistractionAbilityItem - **INHERITS** -> story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.DistractionAbilityItem - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.DistractionAbilityItem.update (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.SccAirstrikeAbilityItem - **INHERITS** -> story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.SccAirstrikeAbilityItem - **INHERITS** -> story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem - **INHERITS** -> story_mode.gui.battle_control.controllers.equipments_items.AbilityItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem.clear (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem._removePrefab (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem._loadPrefab (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem.updateMapCase (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem.getAimingControlMode (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem._cancelPreviousMode (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem._onPrefabLoaded (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem._updateVisual (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.StoryModeArcadeMinefieldControlMode - **INHERITS** -> AvatarInputHandler.MapCaseMode.AracdeMinefieldControleMode (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items - **IMPORTS** -> gui.battle_control.controllers.consumables.equipment_ctrl (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem - **INHERITS** -> story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.isInPreparing (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.update (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem._turnOffMapCase (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem._changeControlMode (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem._activateMapCase (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.clear (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.updateMapCase (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.canDeactivate (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem._onSMReconEntityCreated (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.isInCooldown (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.getAnimationType (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem - **DECLARES_PROPERTY** -> story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.becomeReady (Runtime property descriptor)
- story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryItem - **INHERITS** -> story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem.getAimingControlMode (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem.update (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.AbilityReplayItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.AbilityReplayItem - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.AbilityReplayItem.getAimingControlMode (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.SMReconAbilityEntityComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.SMReconAbilityEntityComponent - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.SMReconAbilityEntityComponent.onSMReconEntityCreated (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.SMReconAbilityEntityComponent - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.SMReconAbilityEntityComponent.onSMReconAbilitySpottedVehicles (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.SMReconAbilityEntityComponent - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.SMReconAbilityEntityComponent.set_spottedVehiclesIDs (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryBaseItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryBaseItem - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryBaseItem.update (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.changeSpace (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.getWaitingWorker (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.createBattle (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.switchAccountEntity (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.attachCursor (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.getAppStateID (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.fini (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.createLobby (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.detachCursor (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.showLobby (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.getSpaceID (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.syncCursor (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.destroyLobby (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.getDefBattleApp (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.init (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.getApp (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.handleKey (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.destroyBattle (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.STAGES - **INHERITS** -> constants.EQUIPMENT_STAGES (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.STAGES - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)