# gui.Scaleform.daapi.view.lobby.strongholds.sound_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.strongholds.sound_controller
- **Objects:** 12
- **Updated:** 2026-12-02 11:02:10

## Objects

### gui.Scaleform.daapi.view.lobby.strongholds.sound_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/strongholds/sound_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "SoundEffectsId", 
    "_StrongholdSoundController", 
    "absolute_import", 
    "g_strongholdSoundController", 
    "sf_lobby"
  ]
}

### gui.Scaleform.daapi.view.lobby.strongholds.sound_controller.SoundEffectsId

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ACTIVATE_ADDITIONAL_BRIEFING", 
    "ACTIVATE_BATTLE_PAYMENTS", 
    "ACTIVATE_DEFENCE_PERIOD", 
    "ACTIVATE_EVACUATION", 
    "ACTIVATE_HEAVY_TRUCKS", 
    "ACTIVATE_MILITARY_MANEUVERS", 
    "ACTIVATE_REQUISITION", 
    "ACTIVATE_SPECIALMISSION", 
    "ACTIVATE_TACTICAL_TRAINING", 
    "BATTLE_ROOM_TIMER_ALERT", 
    "CS_ANIMATION_DIVISION_DOWN", 
    "CS_ANIMATION_DIVISION_UP", 
    "CS_ANIMATION_DIVISION_UP_ALT", 
    "CS_ANIMATION_LEAGUE_DOWN", 
    "CS_ANIMATION_LEAGUE_UP", 
    "DEACTIVATE_DEFENCE_PERIOD", 
    "DYN_SQUAD_STARTING_DYNAMIC_PLATOON", 
    "EARN_CREDITS", 
    "EARN_CREDITS_GOLD", 
    "EARN_CRYSTAL", 
    "EARN_DEFAULT_SOUND", 
    "EARN_EQUIP_COIN", 
    "EARN_EVENT_COIN", 
    "EARN_GOLD", 
    "END_BUILDING_PROCESS_POSTFIX", 
    "ENEMY_DIRECTION_HOVER", 
    "ENEMY_DIRECTION_SELECTED", 
    "FORT_CLAN_WAR_DECLARED", 
    "MY_DIRECTION_SELECTED", 
    "RUDY_DOG", 
    "SELECT_RADIAL_BUTTON", 
    "SPEND_CREDITS", 
    "SPEND_CREDITS_GOLD", 
    "SPEND_CRYSTAL", 
    "SPEND_DEFAULT_SOUND", 
    "SPEND_EVENT_COIN", 
    "SPEND_GOLD", 
    "TRANSPORT_APPROVE", 
    "TRANSPORT_ENTER", 
    "TRANSPORT_EXIT", 
    "TRANSPORT_FIRST_STEP", 
    "TRANSPORT_NEXT_STEP", 
    "_FORT_CLAN_WAR_RESULT_PREFIX", 
    "getEndBuildingProcess", 
    "getFortClanWarResult"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.strongholds.sound_controller.SoundEffectsId.getEndBuildingProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, buildingID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.strongholds.sound_controller.SoundEffectsId"
}

### gui.Scaleform.daapi.view.lobby.strongholds.sound_controller.SoundEffectsId.getFortClanWarResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResult)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.strongholds.sound_controller.SoundEffectsId"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_StrongholdSoundController__playSound", 
    "app", 
    "fini", 
    "init", 
    "playBattleRoomTimerAlert"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController._StrongholdSoundController__playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController"
}

### gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController"
}

### gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController"
}

### gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController"
}

### gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController.playBattleRoomTimerAlert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController"
}

### gui.Scaleform.daapi.view.lobby.strongholds.sound_controller.g_strongholdSoundController

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController"
}

### gui.Scaleform.daapi.view.lobby.strongholds.sound_controller.sf_lobby

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

## Relationships

- gui.Scaleform.daapi.view.lobby.strongholds.sound_controller.sf_lobby - **INHERITS** -> gui.app_loader.decorators.app_getter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.strongholds.sound_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController.app (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController.playBattleRoomTimerAlert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController._StrongholdSoundController__playSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.strongholds.sound_controller.SoundEffectsId - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.strongholds.sound_controller.SoundEffectsId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.strongholds.sound_controller.SoundEffectsId.getEndBuildingProcess (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.strongholds.sound_controller.SoundEffectsId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.strongholds.sound_controller.SoundEffectsId.getFortClanWarResult (Runtime class dictionary)