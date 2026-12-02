# story_mode.gui.sound_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/story_mode.gui.sound_constants
- **Objects:** 56
- **Updated:** 2026-12-02 11:23:02

## Objects

### story_mode.gui.sound_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/sound_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "ABILITY_CANT_ACTIVATE_SOUND", 
    "ABILITY_ON_COOLDOWN_SOUND", 
    "COMMON_SOUND_SPACE", 
    "CONGRATULATION_MUSIC", 
    "CommonSoundSpaceSettings", 
    "DISTRACTION_ABILITY_ACTIVATE_SOUND", 
    "DISTRACTION_ABILITY_CANCEL_SOUND", 
    "DISTRACTION_ABILITY_SET_SOUND", 
    "GAMEMODE_DEFAULT", 
    "GAMEMODE_GROUP", 
    "GAMEMODE_STATE", 
    "HANGAR_GROUP", 
    "HANGAR_STATE", 
    "POST_BATTLE_MUSIC_LOSE", 
    "POST_BATTLE_MUSIC_WIN", 
    "RECON_ABILITY_ACTIVATE_SOUND", 
    "RECON_ABILITY_CANCEL_SOUND", 
    "RECON_ABILITY_DEACTIVATE_SOUND", 
    "RECON_ABILITY_ENGINE_START_SOUND", 
    "RECON_ABILITY_ENGINE_STOP_SOUND", 
    "RECON_ABILITY_SET_SOUND", 
    "RESPAWN_TIMER_SOUND_EVENT", 
    "RESPAWN_TIMER_STATE_GROUP", 
    "RESPAWN_TIMER_STATE_OFF", 
    "RESPAWN_TIMER_STATE_ON", 
    "SMN_ARCADE_ARTILLERY_ACTIVATE_SOUND", 
    "SMN_ARCADE_ARTILLERY_DEACTIVATE_SOUND", 
    "SMN_ARCADE_ARTILLERY_DESTROYER_SOUND", 
    "SMN_ARCADE_ARTILLERY_SET_SOUND", 
    "SMN_ARCADE_ARTILLERY_STATE_GROUP", 
    "SMN_ARCADE_ARTILLERY_STATE_IN", 
    "SMN_ARCADE_ARTILLERY_STATE_OUT", 
    "SOUND_REMAPPING", 
    "STORY_MODE_SOUND_SPACE", 
    "VDAY_LOOT_CAPTURE_COMPLETE_SOUND", 
    "VDAY_LOOT_CAPTURE_PROGRESS_SOUND", 
    "VDAY_LOOT_CAPTURE_RTPC", 
    "VDAY_LOOT_CAPTURE_START_SOUND", 
    "VDAY_LOOT_CAPTURE_STOP_SOUND", 
    "VDAY_SIXTH_SENSE_RTPC_VALUE", 
    "VDAY_SIXTH_SENSE_SOUND_START", 
    "VDAY_SIXTH_SENSE_SOUND_STOP", 
    "absolute_import"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.ABILITY_CANT_ACTIVATE_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_ability_cant_activate

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.ABILITY_ON_COOLDOWN_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_ability_cooldown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.COMMON_SOUND_SPACE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

Lobby_music_garage_story_mode

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.CONGRATULATION_MUSIC

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui_reward_v1_special

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.CommonSoundSpaceSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CommonSoundSpaceSettings(name, entranceStates, exitStates, persistentSounds, stoppableSounds, priorities, autoStart, enterEvent, exitEvent, parentSpace)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "autoStart", 
    "enterEvent", 
    "entranceStates", 
    "exitEvent", 
    "exitStates", 
    "name", 
    "parentSpace", 
    "persistentSounds", 
    "priorities", 
    "stoppableSounds"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.sound_constants.CommonSoundSpaceSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.sound_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.sound_constants.CommonSoundSpaceSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CommonSoundSpaceSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.sound_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.sound_constants.CommonSoundSpaceSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.sound_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.sound_constants.CommonSoundSpaceSettings.autoStart

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.sound_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.sound_constants.CommonSoundSpaceSettings.enterEvent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.sound_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.sound_constants.CommonSoundSpaceSettings.entranceStates

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.sound_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.sound_constants.CommonSoundSpaceSettings.exitEvent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.sound_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.sound_constants.CommonSoundSpaceSettings.exitStates

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.sound_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.sound_constants.CommonSoundSpaceSettings.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.sound_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.sound_constants.CommonSoundSpaceSettings.parentSpace

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.sound_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.sound_constants.CommonSoundSpaceSettings.persistentSounds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.sound_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.sound_constants.CommonSoundSpaceSettings.priorities

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.sound_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.sound_constants.CommonSoundSpaceSettings.stoppableSounds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.sound_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.sound_constants.DISTRACTION_ABILITY_ACTIVATE_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_ability_distraction_activate

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.DISTRACTION_ABILITY_CANCEL_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_ability_distraction_cancel

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.DISTRACTION_ABILITY_SET_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_ability_distraction_set

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.GAMEMODE_DEFAULT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

STATE_gamemode_default

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.GAMEMODE_GROUP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

STATE_gamemode

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.GAMEMODE_STATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

STATE_gamemode_story_mode

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.HANGAR_GROUP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

STATE_hangar_place

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.sound_constants.HANGAR_STATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

STATE_hangar_place_garage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.sound_constants.POST_BATTLE_MUSIC_LOSE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reward_tank_marathon_A122_TS_5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.POST_BATTLE_MUSIC_WIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui_reward_v1_special

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.RECON_ABILITY_ACTIVATE_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_ability_recon_activate

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.RECON_ABILITY_CANCEL_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_ability_recon_cancel

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.RECON_ABILITY_DEACTIVATE_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_ability_recon_reset

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.RECON_ABILITY_ENGINE_START_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_ability_recon_engine_start

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.RECON_ABILITY_ENGINE_STOP_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_ability_recon_engine_stop

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.RECON_ABILITY_SET_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_ability_recon_set

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.RESPAWN_TIMER_SOUND_EVENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_respawn_start

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.sound_constants.RESPAWN_TIMER_STATE_GROUP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

STATE_sm_gameplay_waiting

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### story_mode.gui.sound_constants.RESPAWN_TIMER_STATE_OFF

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

STATE_sm_gameplay_waiting_off

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### story_mode.gui.sound_constants.RESPAWN_TIMER_STATE_ON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

STATE_sm_gameplay_waiting_on

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### story_mode.gui.sound_constants.SMN_ARCADE_ARTILLERY_ACTIVATE_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_dday_ability_active

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.SMN_ARCADE_ARTILLERY_DEACTIVATE_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_dday_ability_deactive

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.SMN_ARCADE_ARTILLERY_DESTROYER_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

eb_ability_inspiration_apply

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### story_mode.gui.sound_constants.SMN_ARCADE_ARTILLERY_SET_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_dday_ability_set

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.SMN_ARCADE_ARTILLERY_STATE_GROUP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

STATE_BR_death_zone_red

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.SMN_ARCADE_ARTILLERY_STATE_IN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

STATE_BR_death_zone_red_in

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.SMN_ARCADE_ARTILLERY_STATE_OUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

STATE_BR_death_zone_red_out

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.SOUND_REMAPPING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

story_mode

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.STORY_MODE_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.VDAY_LOOT_CAPTURE_COMPLETE_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_zone_interest_capture_complete

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.VDAY_LOOT_CAPTURE_PROGRESS_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_zone_interest_capture_progress

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.VDAY_LOOT_CAPTURE_RTPC

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

RTPC_ext_vday_capture_progress

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.VDAY_LOOT_CAPTURE_START_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_zone_interest_capture_start

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.VDAY_LOOT_CAPTURE_STOP_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_zone_interest_capture_stop

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.VDAY_SIXTH_SENSE_RTPC_VALUE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

RTPC_ext_vday_lightbulb_progress

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.VDAY_SIXTH_SENSE_SOUND_START

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_lightbulb_start

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.sound_constants.VDAY_SIXTH_SENSE_SOUND_STOP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_lightbulb_stop

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- story_mode.gui.sound_constants.CommonSoundSpaceSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- story_mode.gui.sound_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> story_mode.gui.sound_constants.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- story_mode.gui.sound_constants.CommonSoundSpaceSettings - **DECLARES_METHOD** -> story_mode.gui.sound_constants.CommonSoundSpaceSettings._make (Runtime class dictionary)
- story_mode.gui.sound_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> story_mode.gui.sound_constants.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- story_mode.gui.sound_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> story_mode.gui.sound_constants.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- story_mode.gui.sound_constants.CommonSoundSpaceSettings - **DECLARES_METHOD** -> story_mode.gui.sound_constants.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- story_mode.gui.sound_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> story_mode.gui.sound_constants.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- story_mode.gui.sound_constants.CommonSoundSpaceSettings - **DECLARES_METHOD** -> story_mode.gui.sound_constants.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- story_mode.gui.sound_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> story_mode.gui.sound_constants.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- story_mode.gui.sound_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> story_mode.gui.sound_constants.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- story_mode.gui.sound_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> story_mode.gui.sound_constants.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- story_mode.gui.sound_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> story_mode.gui.sound_constants.CommonSoundSpaceSettings.name (Runtime property descriptor)
- story_mode.gui.sound_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> story_mode.gui.sound_constants.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- story_mode.gui.sound_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> story_mode.gui.sound_constants.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- story_mode.gui.sound_constants - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)