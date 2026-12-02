# last_stand.gui.sounds.sound_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/last_stand.gui.sounds.sound_constants
- **Objects:** 84
- **Updated:** 2026-12-02 11:21:37

## Objects

### last_stand.gui.sounds.sound_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/sounds/sound_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "ABOUT_GAME_MODE_ENTER", 
    "ABOUT_GAME_MODE_EXIT", 
    "ARENA_BONUS_TYPE", 
    "BATTLE_FINISH", 
    "BATTLE_START", 
    "BOTS_ENGINE", 
    "BOTS_EXPLOSION", 
    "BOTS_SPAWN", 
    "BUNDLE_VIEW_ENTER", 
    "BUNDLE_VIEW_EXIT", 
    "BattleEquipmentPanelSounds", 
    "BattleMusic", 
    "CONST_CONTAINER", 
    "CONSUMABLES_VIEW_ENTER", 
    "CONSUMABLES_VIEW_EXIT", 
    "CONVOY_PROGRESS_RTPC", 
    "CommonSoundSpaceSettings", 
    "DIFFICULTY_SCREEN", 
    "DeathZoneSounds", 
    "Difficulty", 
    "DifficultyFormatter", 
    "DifficultyLevel", 
    "DifficultyState", 
    "DifficultyWindowState", 
    "HANGAR_SOUND_SETTINGS", 
    "HangarSoundStates", 
    "LS_ENTER_EVENT", 
    "LS_EXIT_EVENT", 
    "LS_PREVIEW_ENTER", 
    "LS_PREVIEW_EXIT", 
    "LS_SOUND_REMAPPING", 
    "LastStandVO", 
    "LootSounds", 
    "META_INTRO_ENTER", 
    "META_INTRO_EXIT", 
    "META_STORY_POINT_CLOSE_SOUND", 
    "META_STORY_POINT_OPEN_SOUND", 
    "META_VOICEOVER_BUTTON_CLICK_MUTE", 
    "META_VOICEOVER_BUTTON_CLICK_UNMUTE", 
    "META_VOICEOVER_MUTE", 
    "META_VOICEOVER_UNMUTE", 
    "ObeliskBattleSound", 
    "PBS_ENTER", 
    "PBS_EXIT", 
    "PRE_QUEUE_ENTER", 
    "PRE_QUEUE_EXIT", 
    "PersonalDeathZoneAbilityBossState", 
    "PersonalDeathZoneSounds", 
    "PostMortemSounds", 
    "REWARD_PATH_ENTER", 
    "REWARD_PATH_EXIT", 
    "REWARD_WINDOW_ENTER", 
    "REWARD_WINDOW_EXIT", 
    "RewardState", 
    "SoundLanguage", 
    "States", 
    "StatesGroup", 
    "VEHICLE_OBJ_NAME_PATTERN", 
    "Voiceover", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.ABOUT_GAME_MODE_ENTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_about_event_enter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.ABOUT_GAME_MODE_EXIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_about_event_exit

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_BONUS_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.BATTLE_FINISH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_gameplay_stop

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.BATTLE_START

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_gameplay_start

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.BUNDLE_VIEW_ENTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_exchange_screen_enter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### last_stand.gui.sounds.sound_constants.BUNDLE_VIEW_EXIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_exchange_screen_exit

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### last_stand.gui.sounds.sound_constants.BattleEquipmentPanelSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ACTIVATE", 
    "NOT_READY", 
    "READY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic

### last_stand.gui.sounds.sound_constants.BattleMusic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BOTS_DESTROYED", 
    "WAVE_STARTED", 
    "WIN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.sound_constants.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.sound_constants.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.sound_constants.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.sound_constants.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.sound_constants.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.sound_constants.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.CONSUMABLES_VIEW_ENTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_consumables_enter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.CONSUMABLES_VIEW_EXIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_consumables_exit

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.CONVOY_PROGRESS_RTPC

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

RTPC_ext_ls_boss_bomber

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CommonSoundSpaceSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.autoStart

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.enterEvent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.entranceStates

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.exitEvent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.exitStates

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.parentSpace

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.persistentSounds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.priorities

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.stoppableSounds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.sounds.sound_constants.DeathZoneSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "DAMAGE", 
    "ENTER", 
    "LEAVE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### last_stand.gui.sounds.sound_constants.Difficulty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT", 
    "EASY", 
    "HARD", 
    "MEDIUM", 
    "_DIFFICULTY_BY_ARENA_BONUS_TYPE", 
    "getDifficultyByArenaBonusType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.Difficulty.getDifficultyByArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.sound_constants.Difficulty"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.DifficultyFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.DifficultyLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "EASY", 
    "HARD", 
    "MEDIUM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.DifficultyLevel._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.sound_constants.DifficultyLevel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.sounds.sound_constants.DifficultyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GROUP", 
    "VALUE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.DifficultyState.VALUE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.sound_constants.DifficultyState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.DifficultyWindowState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "CLOSE", 
    "GROUP", 
    "OPEN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### last_stand.gui.sounds.sound_constants.HANGAR_SOUND_SETTINGS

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### last_stand.gui.sounds.sound_constants.HangarSoundStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ALL_VEHICLES_OFF", 
    "ALL_VEHICLES_ON", 
    "PLACE", 
    "PLACE_GARAGE", 
    "SPACE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.sounds.sound_constants.HangarSoundStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.sound_constants.HangarSoundStates"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.sounds.sound_constants.LS_ENTER_EVENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_main_enter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.sounds.sound_constants.LS_EXIT_EVENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_main_exit

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.sounds.sound_constants.LS_PREVIEW_ENTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_hw_hangar_tank_preview_enter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Equipment and Consumables

### last_stand.gui.sounds.sound_constants.LS_PREVIEW_EXIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_hw_hangar_tank_preview_exit

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Equipment and Consumables

### last_stand.gui.sounds.sound_constants.LS_SOUND_REMAPPING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

last_stand_remapping

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.LastStandVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ALLY_1_TANKS_LEFT", 
    "ALLY_2_TANKS_LEFT", 
    "ALLY_3_TANKS_LEFT", 
    "ALLY_4_TANKS_LEFT", 
    "BATTLE_STARTED", 
    "LOSE", 
    "ONE_MINUTE_LEFT", 
    "PLAYER_DEAD", 
    "WAVE_2_STARTED", 
    "WAVE_3_STARTED", 
    "WAVE_4_STARTED", 
    "WAVE_5_STARTED", 
    "WAVE_FINISHED", 
    "WIN", 
    "getAllyTanksLeftVO", 
    "getWaveStartedVO"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.LastStandVO.getAllyTanksLeftVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, alliesAliveCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.sound_constants.LastStandVO"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.sounds.sound_constants.LastStandVO.getWaveStartedVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, phase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.sound_constants.LastStandVO"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.LootSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "Ally", 
    "Player"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.LootSounds.Ally

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.sound_constants.LootSounds"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.LootSounds.Player

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.sound_constants.LootSounds"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.META_INTRO_ENTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_info_objectives_enter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.META_INTRO_EXIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_info_objectives_exit

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.META_STORY_POINT_CLOSE_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_quantum{}_exit

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.META_STORY_POINT_OPEN_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_quantum{}_enter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.META_VOICEOVER_BUTTON_CLICK_MUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_quantum_button_sound_off

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.META_VOICEOVER_BUTTON_CLICK_UNMUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_quantum_button_sound_on

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.META_VOICEOVER_MUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_quantum_sound_off

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.META_VOICEOVER_UNMUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_quantum_sound_on

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.ObeliskBattleSound

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "HIT_2D", 
    "HIT_3D"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.PBS_ENTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_pbs_screen_enter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.PBS_EXIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_pbs_screen_exit

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.PRE_QUEUE_ENTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_matchmaker_enter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.sounds.sound_constants.PRE_QUEUE_EXIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_matchmaker_exit

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.sounds.sound_constants.PersonalDeathZoneAbilityBossState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ENTER", 
    "EXIT", 
    "GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### last_stand.gui.sounds.sound_constants.PersonalDeathZoneSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ACTIVATION", 
    "DEACTIVATION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### last_stand.gui.sounds.sound_constants.PostMortemSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "OFF", 
    "ON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.REWARD_PATH_ENTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_reward_path_enter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Progression and Economy

### last_stand.gui.sounds.sound_constants.REWARD_PATH_EXIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_reward_path_exit

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Progression and Economy

### last_stand.gui.sounds.sound_constants.REWARD_WINDOW_ENTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_reward_screen_enter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### last_stand.gui.sounds.sound_constants.REWARD_WINDOW_EXIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_reward_screen_exit

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### last_stand.gui.sounds.sound_constants.RewardState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "GENERAL_OFF", 
    "GENERAL_ON", 
    "GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### last_stand.gui.sounds.sound_constants.SoundLanguage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "LANGUAGE_RU", 
    "LANGUAGE_UA", 
    "RU_VOICEOVER_REALM_CODES", 
    "VOICEOVER_CN", 
    "VOICEOVER_EN", 
    "VOICEOVER_LOCALIZATION_SWITCH", 
    "VOICEOVER_RU", 
    "VOICEOVER_UA"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.sounds.sound_constants.States

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "HANGAR_FILTERED_OFF", 
    "HANGAR_FILTERED_ON", 
    "HANGAR_PLACE_GARAGE", 
    "HANGAR_PLACE_TASKS_BATTLE_MATTERS", 
    "HANGAR_PLACE_TASKS_DAILY", 
    "HANGAR_PLACE_TASKS_EVENTS", 
    "HANGAR_PLACE_TASKS_MISSIONS", 
    "OVERLAY_HANGAR_GENERAL_OFF", 
    "OVERLAY_HANGAR_GENERAL_ON", 
    "VIDEO_OVERLAY_OFF", 
    "VIDEO_OVERLAY_ON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.StatesGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "HANGAR_FILTERED", 
    "HANGAR_PLACE", 
    "HANGAR_PLACE_BATTLE_PASS", 
    "HANGAR_PLACE_TASKS", 
    "OVERLAY_HANGAR_GENERAL", 
    "VIDEO_OVERLAY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.VEHICLE_OBJ_NAME_PATTERN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lsVehicleSound_{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.sounds.sound_constants.Voiceover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_difficultyCtrl", 
    "play"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.sounds.sound_constants.Voiceover.play

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.sound_constants.Voiceover"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- last_stand.gui.sounds.sound_constants.HangarSoundStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.HangarSoundStates - **DECLARES_METHOD** -> last_stand.gui.sounds.sound_constants.HangarSoundStates._member_type_ (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.BattleMusic - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.DifficultyWindowState - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.States - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.SoundLanguage - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings - **DECLARES_METHOD** -> last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings._make (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings - **DECLARES_METHOD** -> last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings - **DECLARES_METHOD** -> last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.name (Runtime property descriptor)
- last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- last_stand.gui.sounds.sound_constants.DeathZoneSounds - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.ObeliskBattleSound - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.ARENA_BONUS_TYPE - **INHERITS** -> constants.ARENA_BONUS_TYPE (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.ARENA_BONUS_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.Voiceover - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.Voiceover - **DECLARES_METHOD** -> last_stand.gui.sounds.sound_constants.Voiceover.play (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.RewardState - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.PostMortemSounds - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.StatesGroup - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.LastStandVO - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.LastStandVO - **DECLARES_METHOD** -> last_stand.gui.sounds.sound_constants.LastStandVO.getAllyTanksLeftVO (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.LastStandVO - **DECLARES_METHOD** -> last_stand.gui.sounds.sound_constants.LastStandVO.getWaveStartedVO (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.PersonalDeathZoneSounds - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.DifficultyState - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.DifficultyState - **DECLARES_METHOD** -> last_stand.gui.sounds.sound_constants.DifficultyState.VALUE (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.DifficultyLevel - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.DifficultyLevel - **DECLARES_METHOD** -> last_stand.gui.sounds.sound_constants.DifficultyLevel._member_type_ (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.BattleEquipmentPanelSounds - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.DifficultyFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.PersonalDeathZoneAbilityBossState - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- last_stand.gui.sounds.sound_constants.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.CONST_CONTAINER - **DECLARES_METHOD** -> last_stand.gui.sounds.sound_constants.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.CONST_CONTAINER - **DECLARES_METHOD** -> last_stand.gui.sounds.sound_constants.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.CONST_CONTAINER - **DECLARES_METHOD** -> last_stand.gui.sounds.sound_constants.CONST_CONTAINER.getIterator (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.CONST_CONTAINER - **DECLARES_METHOD** -> last_stand.gui.sounds.sound_constants.CONST_CONTAINER.hasValue (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.CONST_CONTAINER - **DECLARES_METHOD** -> last_stand.gui.sounds.sound_constants.CONST_CONTAINER.ALL (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.CONST_CONTAINER - **DECLARES_METHOD** -> last_stand.gui.sounds.sound_constants.CONST_CONTAINER.hasKey (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.Difficulty - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.Difficulty - **DECLARES_METHOD** -> last_stand.gui.sounds.sound_constants.Difficulty.getDifficultyByArenaBonusType (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.LootSounds - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.LootSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.sound_constants.LootSounds.Player (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.LootSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.sound_constants.LootSounds.Ally (Runtime class dictionary)