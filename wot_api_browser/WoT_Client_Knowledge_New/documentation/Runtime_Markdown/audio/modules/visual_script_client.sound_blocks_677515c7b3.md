# visual_script_client.sound_blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/visual_script_client.sound_blocks
- **Objects:** 91
- **Updated:** 2026-12-02 11:23:37

## Objects

### visual_script_client.sound_blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/visual_script_client/sound_blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "ASPECT", 
    "BattleReplay", 
    "BigWorld", 
    "Block", 
    "Create2DSound", 
    "Create3DSound", 
    "EDITOR_TYPE", 
    "GetSoundName", 
    "IsSoundPlaying", 
    "Meta", 
    "MusicControllerWWISE", 
    "PlayCombatMusic", 
    "PlayGlobalSound", 
    "PlaySound", 
    "PlaySoundOnVehicleSoundObject", 
    "SLOT_TYPE", 
    "ScheduleDelayedSound2D", 
    "SetGlobalSoundRTPC", 
    "SetGlobalSoundState", 
    "SetGlobalSoundSwitch", 
    "SetMusicSkipArenaChanges", 
    "SetMutedSounds", 
    "SetSoundRTPC", 
    "SetSoundSwitch", 
    "SoundGroups", 
    "SoundMeta", 
    "StopSound", 
    "TriggerSoundOnEngine", 
    "Vehicular", 
    "_logger", 
    "absolute_import", 
    "arrayOf", 
    "dependencyImporter", 
    "errorVScript", 
    "helpers", 
    "logging", 
    "tankStructure"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.ASPECT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.Block

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_getInitParams", 
    "_getSlots", 
    "_makeDataInputSlot", 
    "_makeDataOutputSlot", 
    "_makeEventInputSlot", 
    "_makeEventOutputSlot", 
    "_writeLog", 
    "blockId", 
    "captionText", 
    "isOnFinishScriptCallRequired", 
    "isOnStartScriptCallRequired", 
    "onFinishScript", 
    "onStartScript", 
    "planName", 
    "validate", 
    "validateAllRequired"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Controls and Input

### visual_script_client.sound_blocks.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Controls and Input

### visual_script_client.sound_blocks.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### visual_script_client.sound_blocks.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text

### visual_script_client.sound_blocks.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Security and Validation

### visual_script_client.sound_blocks.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Security and Validation

### visual_script_client.sound_blocks.Create2DSound

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.Create2DSound._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.Create2DSound"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.Create3DSound

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.Create3DSound._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.Create3DSound"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.EDITOR_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "COMPLEX_KEY_SELECTOR", 
    "ENUM_SELECTOR", 
    "NONE", 
    "STR_KEY_SELECTOR", 
    "VEHICLE_NAME_SELECTOR", 
    "VEHICLE_PRESET_SELECTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.GetSoundName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.GetSoundName._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.GetSoundName"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.IsSoundPlaying

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.IsSoundPlaying._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.IsSoundPlaying"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.Meta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon", 
    "blockModule", 
    "blockName", 
    "initParams", 
    "mode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.Meta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.Meta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.Meta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.Meta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.Meta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.Meta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.Meta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.Meta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.Meta.blockModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.Meta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.Meta.blockName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.Meta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.Meta.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.Meta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.Meta.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.Meta"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.PlayCombatMusic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_doMute", 
    "_doPlay", 
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.PlayCombatMusic._doMute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.PlayCombatMusic"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.PlayCombatMusic._doPlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.PlayCombatMusic"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.PlayCombatMusic._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, play)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.PlayCombatMusic"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.PlayCombatMusic.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.PlayCombatMusic"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.PlayGlobalSound

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.PlayGlobalSound._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.PlayGlobalSound"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.PlaySound

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_PlaySound__onSoundEnd", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.PlaySound._PlaySound__onSoundEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.PlaySound"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.PlaySound._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.PlaySound"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.PlaySoundOnVehicleSoundObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_TANK_SOUND_OBJ_NAME_TO_INDEX", 
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### visual_script_client.sound_blocks.PlaySoundOnVehicleSoundObject._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.PlaySoundOnVehicleSoundObject"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### visual_script_client.sound_blocks.SLOT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.ScheduleDelayedSound2D

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ScheduleDelayedSound2D__cancelTimer", 
    "_ScheduleDelayedSound2D__initDefaults", 
    "_ScheduleDelayedSound2D__playSound", 
    "_ScheduleDelayedSound2D__playSoundAfterDelay", 
    "_ScheduleDelayedSound2D__start", 
    "_ScheduleDelayedSound2D__startTimer", 
    "_ScheduleDelayedSound2D__stop", 
    "_ScheduleDelayedSound2D__stopSound", 
    "captionText", 
    "onFinishScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

**Additional Topics:** Timers and Scheduling

### visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__cancelTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.ScheduleDelayedSound2D"
}

**Additional Topics:** Timers and Scheduling

### visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__initDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.ScheduleDelayedSound2D"
}

**Additional Topics:** Timers and Scheduling

### visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.ScheduleDelayedSound2D"
}

**Additional Topics:** Timers and Scheduling

### visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__playSoundAfterDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.ScheduleDelayedSound2D"
}

**Additional Topics:** Timers and Scheduling

### visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.ScheduleDelayedSound2D"
}

**Additional Topics:** Timers and Scheduling

### visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__startTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delay)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.ScheduleDelayedSound2D"
}

**Additional Topics:** Timers and Scheduling

### visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.ScheduleDelayedSound2D"
}

**Additional Topics:** Timers and Scheduling

### visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__stopSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.ScheduleDelayedSound2D"
}

**Additional Topics:** Timers and Scheduling

### visual_script_client.sound_blocks.ScheduleDelayedSound2D.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.ScheduleDelayedSound2D"
}

**Additional Topics:** Timers and Scheduling

### visual_script_client.sound_blocks.ScheduleDelayedSound2D.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.ScheduleDelayedSound2D"
}

**Additional Topics:** Timers and Scheduling

### visual_script_client.sound_blocks.SetGlobalSoundRTPC

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_setValue"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.SetGlobalSoundRTPC._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.SetGlobalSoundRTPC"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.SetGlobalSoundState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_setValue"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.SetGlobalSoundState._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.SetGlobalSoundState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.SetGlobalSoundSwitch

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_setValue"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.SetGlobalSoundSwitch._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.SetGlobalSoundSwitch"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.SetMusicSkipArenaChanges

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.SetMusicSkipArenaChanges._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.SetMusicSkipArenaChanges"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.SetMusicSkipArenaChanges.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.SetMusicSkipArenaChanges"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.SetMutedSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_execute", 
    "blockAspects", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.SetMutedSounds._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.SetMutedSounds"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.SetMutedSounds.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.SetMutedSounds"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.SetMutedSounds.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.SetMutedSounds"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Security and Validation

### visual_script_client.sound_blocks.SetSoundRTPC

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_setValue"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.SetSoundRTPC._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.SetSoundRTPC"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.SetSoundSwitch

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_setValue"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.SetSoundSwitch._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.SetSoundSwitch"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.SoundMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.SoundMeta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.SoundMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.SoundMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.SoundMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.SoundMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.SoundMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.SoundMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.SoundMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.StopSound

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.StopSound._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.StopSound"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.TriggerSoundOnEngine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.sound_blocks.SoundMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.TriggerSoundOnEngine._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.sound_blocks.TriggerSoundOnEngine"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Logging and Diagnostics

### visual_script_client.sound_blocks.arrayOf

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.dependencyImporter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*modules)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script_client.sound_blocks.errorVScript

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (owner, msg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

## Relationships

- visual_script_client.sound_blocks.TriggerSoundOnEngine - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.TriggerSoundOnEngine - **INHERITS** -> visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.TriggerSoundOnEngine - **DECLARES_METHOD** -> visual_script_client.sound_blocks.TriggerSoundOnEngine._execute (Runtime class dictionary)
- visual_script_client.sound_blocks.SetGlobalSoundState - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.SetGlobalSoundState - **INHERITS** -> visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.SetGlobalSoundState - **DECLARES_METHOD** -> visual_script_client.sound_blocks.SetGlobalSoundState._setValue (Runtime class dictionary)
- visual_script_client.sound_blocks.ScheduleDelayedSound2D - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.ScheduleDelayedSound2D - **INHERITS** -> visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.ScheduleDelayedSound2D - **DECLARES_METHOD** -> visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__start (Runtime class dictionary)
- visual_script_client.sound_blocks.ScheduleDelayedSound2D - **DECLARES_METHOD** -> visual_script_client.sound_blocks.ScheduleDelayedSound2D.onFinishScript (Runtime class dictionary)
- visual_script_client.sound_blocks.ScheduleDelayedSound2D - **DECLARES_METHOD** -> visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__playSound (Runtime class dictionary)
- visual_script_client.sound_blocks.ScheduleDelayedSound2D - **DECLARES_METHOD** -> visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__stop (Runtime class dictionary)
- visual_script_client.sound_blocks.ScheduleDelayedSound2D - **DECLARES_METHOD** -> visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__stopSound (Runtime class dictionary)
- visual_script_client.sound_blocks.ScheduleDelayedSound2D - **DECLARES_METHOD** -> visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__startTimer (Runtime class dictionary)
- visual_script_client.sound_blocks.ScheduleDelayedSound2D - **DECLARES_METHOD** -> visual_script_client.sound_blocks.ScheduleDelayedSound2D.captionText (Runtime class dictionary)
- visual_script_client.sound_blocks.ScheduleDelayedSound2D - **DECLARES_METHOD** -> visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__playSoundAfterDelay (Runtime class dictionary)
- visual_script_client.sound_blocks.ScheduleDelayedSound2D - **DECLARES_METHOD** -> visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__initDefaults (Runtime class dictionary)
- visual_script_client.sound_blocks.ScheduleDelayedSound2D - **DECLARES_METHOD** -> visual_script_client.sound_blocks.ScheduleDelayedSound2D._ScheduleDelayedSound2D__cancelTimer (Runtime class dictionary)
- visual_script_client.sound_blocks - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- visual_script_client.sound_blocks - **IMPORTS** -> MusicControllerWWISE (Runtime module namespace reference)
- visual_script_client.sound_blocks - **IMPORTS** -> Vehicular (Runtime module namespace reference)
- visual_script_client.sound_blocks.SetMutedSounds - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.SetMutedSounds - **INHERITS** -> visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.SetMutedSounds - **DECLARES_METHOD** -> visual_script_client.sound_blocks.SetMutedSounds.blockAspects (Runtime class dictionary)
- visual_script_client.sound_blocks.SetMutedSounds - **DECLARES_METHOD** -> visual_script_client.sound_blocks.SetMutedSounds._execute (Runtime class dictionary)
- visual_script_client.sound_blocks.SetMutedSounds - **DECLARES_METHOD** -> visual_script_client.sound_blocks.SetMutedSounds.validate (Runtime class dictionary)
- visual_script_client.sound_blocks.StopSound - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.StopSound - **INHERITS** -> visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.StopSound - **DECLARES_METHOD** -> visual_script_client.sound_blocks.StopSound._execute (Runtime class dictionary)
- visual_script_client.sound_blocks.SetSoundRTPC - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.SetSoundRTPC - **INHERITS** -> visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.SetSoundRTPC - **DECLARES_METHOD** -> visual_script_client.sound_blocks.SetSoundRTPC._setValue (Runtime class dictionary)
- visual_script_client.sound_blocks.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.sound_blocks.SetMusicSkipArenaChanges - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.SetMusicSkipArenaChanges - **INHERITS** -> visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.SetMusicSkipArenaChanges - **DECLARES_METHOD** -> visual_script_client.sound_blocks.SetMusicSkipArenaChanges._execute (Runtime class dictionary)
- visual_script_client.sound_blocks.SetMusicSkipArenaChanges - **DECLARES_METHOD** -> visual_script_client.sound_blocks.SetMusicSkipArenaChanges.blockAspects (Runtime class dictionary)
- visual_script_client.sound_blocks - **IMPORTS** -> vehicle_systems.tankStructure (Runtime module namespace reference)
- visual_script_client.sound_blocks.GetSoundName - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.GetSoundName - **INHERITS** -> visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.GetSoundName - **DECLARES_METHOD** -> visual_script_client.sound_blocks.GetSoundName._execute (Runtime class dictionary)
- visual_script_client.sound_blocks.EDITOR_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.sound_blocks - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- visual_script_client.sound_blocks.PlaySoundOnVehicleSoundObject - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.PlaySoundOnVehicleSoundObject - **INHERITS** -> visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.PlaySoundOnVehicleSoundObject - **DECLARES_METHOD** -> visual_script_client.sound_blocks.PlaySoundOnVehicleSoundObject._execute (Runtime class dictionary)
- visual_script_client.sound_blocks.SetGlobalSoundRTPC - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.SetGlobalSoundRTPC - **INHERITS** -> visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.SetGlobalSoundRTPC - **DECLARES_METHOD** -> visual_script_client.sound_blocks.SetGlobalSoundRTPC._setValue (Runtime class dictionary)
- visual_script_client.sound_blocks.SetSoundSwitch - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.SetSoundSwitch - **INHERITS** -> visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.SetSoundSwitch - **DECLARES_METHOD** -> visual_script_client.sound_blocks.SetSoundSwitch._setValue (Runtime class dictionary)
- visual_script_client.sound_blocks - **IMPORTS** -> logging (Runtime module namespace reference)
- visual_script_client.sound_blocks.Create3DSound - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.Create3DSound - **INHERITS** -> visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.Create3DSound - **DECLARES_METHOD** -> visual_script_client.sound_blocks.Create3DSound._execute (Runtime class dictionary)
- visual_script_client.sound_blocks.PlayGlobalSound - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.PlayGlobalSound - **INHERITS** -> visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.PlayGlobalSound - **DECLARES_METHOD** -> visual_script_client.sound_blocks.PlayGlobalSound._execute (Runtime class dictionary)
- visual_script_client.sound_blocks - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- visual_script_client.sound_blocks.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.sound_blocks.Meta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.sound_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.sound_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script_client.sound_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.sound_blocks.Meta.blockName (Runtime class dictionary)
- visual_script_client.sound_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.sound_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script_client.sound_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.sound_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script_client.sound_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.sound_blocks.Meta.mode (Runtime class dictionary)
- visual_script_client.sound_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.sound_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script_client.sound_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.sound_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script_client.sound_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.sound_blocks.Meta.initParams (Runtime class dictionary)
- visual_script_client.sound_blocks - **IMPORTS** -> helpers (Runtime module namespace reference)
- visual_script_client.sound_blocks.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.sound_blocks.Block - **DECLARES_METHOD** -> visual_script_client.sound_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.sound_blocks.Block - **DECLARES_METHOD** -> visual_script_client.sound_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.sound_blocks.Block - **DECLARES_METHOD** -> visual_script_client.sound_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.sound_blocks.Block - **DECLARES_METHOD** -> visual_script_client.sound_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.sound_blocks.Block - **DECLARES_METHOD** -> visual_script_client.sound_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.sound_blocks.Block - **DECLARES_METHOD** -> visual_script_client.sound_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.sound_blocks.Block - **DECLARES_METHOD** -> visual_script_client.sound_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.sound_blocks.Block - **DECLARES_METHOD** -> visual_script_client.sound_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.sound_blocks.Block - **DECLARES_METHOD** -> visual_script_client.sound_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.sound_blocks.Block - **DECLARES_METHOD** -> visual_script_client.sound_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.sound_blocks.Block - **DECLARES_METHOD** -> visual_script_client.sound_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.sound_blocks.Block - **DECLARES_METHOD** -> visual_script_client.sound_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.sound_blocks.Block - **DECLARES_METHOD** -> visual_script_client.sound_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.sound_blocks.Block - **DECLARES_METHOD** -> visual_script_client.sound_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.sound_blocks.Block - **DECLARES_METHOD** -> visual_script_client.sound_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.sound_blocks.Block - **DECLARES_METHOD** -> visual_script_client.sound_blocks.Block.captionText (Runtime class dictionary)
- visual_script_client.sound_blocks.SetGlobalSoundSwitch - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.SetGlobalSoundSwitch - **INHERITS** -> visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.SetGlobalSoundSwitch - **DECLARES_METHOD** -> visual_script_client.sound_blocks.SetGlobalSoundSwitch._setValue (Runtime class dictionary)
- visual_script_client.sound_blocks.PlayCombatMusic - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.PlayCombatMusic - **INHERITS** -> visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.PlayCombatMusic - **DECLARES_METHOD** -> visual_script_client.sound_blocks.PlayCombatMusic._doMute (Runtime class dictionary)
- visual_script_client.sound_blocks.PlayCombatMusic - **DECLARES_METHOD** -> visual_script_client.sound_blocks.PlayCombatMusic._doPlay (Runtime class dictionary)
- visual_script_client.sound_blocks.PlayCombatMusic - **DECLARES_METHOD** -> visual_script_client.sound_blocks.PlayCombatMusic._execute (Runtime class dictionary)
- visual_script_client.sound_blocks.PlayCombatMusic - **DECLARES_METHOD** -> visual_script_client.sound_blocks.PlayCombatMusic.blockAspects (Runtime class dictionary)
- visual_script_client.sound_blocks.PlaySound - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.PlaySound - **INHERITS** -> visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.PlaySound - **DECLARES_METHOD** -> visual_script_client.sound_blocks.PlaySound._PlaySound__onSoundEnd (Runtime class dictionary)
- visual_script_client.sound_blocks.PlaySound - **DECLARES_METHOD** -> visual_script_client.sound_blocks.PlaySound._execute (Runtime class dictionary)
- visual_script_client.sound_blocks.Create2DSound - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.Create2DSound - **INHERITS** -> visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.Create2DSound - **DECLARES_METHOD** -> visual_script_client.sound_blocks.Create2DSound._execute (Runtime class dictionary)
- visual_script_client.sound_blocks.IsSoundPlaying - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.sound_blocks.IsSoundPlaying - **INHERITS** -> visual_script_client.sound_blocks.SoundMeta (Runtime class __bases__)
- visual_script_client.sound_blocks.IsSoundPlaying - **DECLARES_METHOD** -> visual_script_client.sound_blocks.IsSoundPlaying._execute (Runtime class dictionary)
- visual_script_client.sound_blocks - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- visual_script_client.sound_blocks.SoundMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.sound_blocks.SoundMeta - **DECLARES_METHOD** -> visual_script_client.sound_blocks.SoundMeta.blockCategory (Runtime class dictionary)
- visual_script_client.sound_blocks.SoundMeta - **DECLARES_METHOD** -> visual_script_client.sound_blocks.SoundMeta.blockColor (Runtime class dictionary)
- visual_script_client.sound_blocks.SoundMeta - **DECLARES_METHOD** -> visual_script_client.sound_blocks.SoundMeta.blockAspects (Runtime class dictionary)
- visual_script_client.sound_blocks.SoundMeta - **DECLARES_METHOD** -> visual_script_client.sound_blocks.SoundMeta.blockIcon (Runtime class dictionary)