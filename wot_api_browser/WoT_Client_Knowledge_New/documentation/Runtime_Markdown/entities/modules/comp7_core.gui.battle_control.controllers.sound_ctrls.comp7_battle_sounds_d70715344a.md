# comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds
- **Objects:** 176
- **Updated:** 2026-12-02 10:58:32

## Objects

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BAN_PROGRESSION_SOUND_SPACE", 
    "BAN_VIEW_SOUND_SPACE", 
    "BigWorld", 
    "CONST_CONTAINER", 
    "CallbackDelayer", 
    "CommonSoundSpaceSettings", 
    "Comp7BattleSoundController", 
    "ENEMY_VEHICLE_ID", 
    "EQUIPMENT_STAGES", 
    "Enum", 
    "IBattleSessionProvider", 
    "IlluminationFlareTargetController", 
    "PoiBlockReasons", 
    "PoiStatus", 
    "SOUNDS", 
    "SoundGroups", 
    "SoundPlayer", 
    "SoundPlayersBattleController", 
    "StunInfo", 
    "TankSoundObjectsIndexes", 
    "VEHICLE_VIEW_STATE", 
    "VehicleStateSoundPlayer", 
    "WWISE", 
    "_ArtilleryAreaParams", 
    "_ArtillerySoundPlayer", 
    "_BuffSNSoundPlayer", 
    "_EQUIPMENT_ACTIVATED_SOUNDS", 
    "_EQUIPMENT_ARTILLERY_NAMES", 
    "_EQUIPMENT_DEACTIVATED_SOUNDS", 
    "_EQUIPMENT_PREPARING_CANCEL_SOUNDS", 
    "_EQUIPMENT_PREPARING_START_SOUNDS", 
    "_EQUIPMENT_PRE_DEACTIVATION_SOUNDS", 
    "_EquipmentStateSoundPlayer", 
    "_EquipmentZoneSoundPlayer", 
    "_PoiSNSoundPlayer", 
    "_PoiVehicleState", 
    "_PreDeactivationParams", 
    "_PrebattleSoundPlayer", 
    "_RoleSkillSoundPlayer", 
    "_getPlayerVehicle", 
    "_logger", 
    "_play2d", 
    "_playVehiclePC", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "logging", 
    "namedtuple", 
    "nextTick", 
    "partial", 
    "reprSlots", 
    "typing"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.BAN_PROGRESSION_SOUND_SPACE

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

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.BAN_VIEW_SOUND_SPACE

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

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER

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

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Damage and Destruction

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings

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

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CommonSoundSpaceSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.autoStart

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.enterEvent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.entranceStates

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.exitEvent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.exitStates

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.parentSpace

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.persistentSounds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.priorities

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.stoppableSounds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Comp7BattleSoundController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_initializeSoundPlayers", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Comp7BattleSoundController._initializeSoundPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Comp7BattleSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Comp7BattleSoundController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Comp7BattleSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Comp7BattleSoundController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Comp7BattleSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.ENEMY_VEHICLE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.EQUIPMENT_STAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "COOLDOWN", 
    "DEPLOYING", 
    "EXHAUSTED", 
    "INTERRUPTED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "SHARED_COOLDOWN", 
    "STARTUP_COOLDOWN", 
    "UNAVAILABLE", 
    "WAIT_FOR_CHOICE", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.EQUIPMENT_STAGES.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.EQUIPMENT_STAGES"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Enum"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Enum"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Visual Effects, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Ballistics and Shells, Battle Logic, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_IlluminationFlareTargetController__onMarkersManagerMarkersCreated", 
    "_IlluminationFlareTargetController__onVehicleControlling", 
    "_IlluminationFlareTargetController__update", 
    "onDestroy", 
    "session", 
    "set_spottedMarker"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController._IlluminationFlareTargetController__onMarkersManagerMarkersCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController._IlluminationFlareTargetController__onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController._IlluminationFlareTargetController__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController.set_spottedMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Detection and Visibility, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.PoiBlockReasons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "DAMAGE", 
    "EQUIPMENT", 
    "OVERTURNED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.PoiBlockReasons._member_type_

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
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.PoiBlockReasons"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.PoiStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ACTIVE", 
    "CAPTURING", 
    "COOLDOWN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.PoiStatus._member_type_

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
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.PoiStatus"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SOUNDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "GENERAL_STATE", 
    "GENERAL_STATE_OFF", 
    "GENERAL_STATE_ON", 
    "PROGRESSBAR_START", 
    "PROGRESSBAR_STOP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_playSound2D", 
    "_subscribe", 
    "_unsubscribe", 
    "destroy", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer._playSound2D

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SoundPlayersBattleController__destroyPlayers", 
    "_initializeSoundPlayers", 
    "_startPlayers", 
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController._SoundPlayersBattleController__destroyPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController"
}

**Additional Topics:** Battle Logic, Sound and Audio, Damage and Destruction, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController._initializeSoundPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController._startPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

StunInfo(startTime, endTime, duration, totalTime)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "duration", 
    "endTime", 
    "startTime", 
    "totalTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new StunInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new StunInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo.duration

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo.endTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo.startTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo.totalTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.TankSoundObjectsIndexes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CHASSIS", 
    "COUNT", 
    "ENGINE", 
    "GUN", 
    "HIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VEHICLE_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_onSwitchViewPoint", 
    "_onVehicleStateUpdated", 
    "_sessionProvider", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer._onSwitchViewPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer"
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtilleryAreaParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "endTime", 
    "position", 
    "radius", 
    "threatsCurrentVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ArtillerySoundPlayer__ARTILLERY_DAMAGE_PC", 
    "_ArtillerySoundPlayer__ARTILLERY_ENTER", 
    "_ArtillerySoundPlayer__ARTILLERY_EXIT", 
    "_ArtillerySoundPlayer__onEquipmentAreaCreated", 
    "_ArtillerySoundPlayer__sessionProvider", 
    "_ArtillerySoundPlayer__updateAttack", 
    "_subscribe", 
    "_unsubscribe", 
    "destroy", 
    "init"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayer"
  ]
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer._ArtillerySoundPlayer__onEquipmentAreaCreated

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Sound and Audio, Battle Logic

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer._ArtillerySoundPlayer__updateAttack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Damage and Destruction

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._BuffSNSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BuffSNSoundPlayer__EQUIPMENT_STATE_ACTIVATED", 
    "_BuffSNSoundPlayer__RESET_ABILITY", 
    "_onVehicleStateUpdated"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._BuffSNSoundPlayer._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._BuffSNSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_EquipmentStateSoundPlayer__POI_EQUIPMENT_ACTIVATED", 
    "_EquipmentStateSoundPlayer__clearActiveEquipment", 
    "_EquipmentStateSoundPlayer__onEquipmentUpdated", 
    "_EquipmentStateSoundPlayer__onPoiEquipmentUsed", 
    "_EquipmentStateSoundPlayer__play2dFromMapping", 
    "_EquipmentStateSoundPlayer__play2dFromMappingDelayed", 
    "_EquipmentStateSoundPlayer__sessionProvider", 
    "_onSwitchViewPoint", 
    "_onVehicleStateUpdated", 
    "_subscribe", 
    "_unsubscribe", 
    "destroy", 
    "init"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer"
  ]
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._EquipmentStateSoundPlayer__clearActiveEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._EquipmentStateSoundPlayer__onEquipmentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._EquipmentStateSoundPlayer__onPoiEquipmentUsed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipment, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._EquipmentStateSoundPlayer__play2dFromMapping

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._EquipmentStateSoundPlayer__play2dFromMappingDelayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundsMapping, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._onSwitchViewPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Sound and Audio, Battle Logic

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, Events and Handlers

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, Events and Handlers

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, Damage and Destruction

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_EquipmentZoneSoundPlayer__EQUIPMENT_ZONE_ENTER", 
    "_EquipmentZoneSoundPlayer__EQUIPMENT_ZONE_EXIT", 
    "_EquipmentZoneSoundPlayer__EQUIPMENT_ZONE_STATE", 
    "_EquipmentZoneSoundPlayer__checkSource", 
    "_EquipmentZoneSoundPlayer__clearActiveEquipment", 
    "_EquipmentZoneSoundPlayer__sessionProvider", 
    "_EquipmentZoneSoundPlayer__setZoneState", 
    "_EquipmentZoneSoundPlayer__stateIsActive", 
    "_onSwitchViewPoint", 
    "_onVehicleStateUpdated", 
    "destroy"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer"
  ]
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer._EquipmentZoneSoundPlayer__checkSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer._EquipmentZoneSoundPlayer__clearActiveEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer._EquipmentZoneSoundPlayer__setZoneState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, enter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer._EquipmentZoneSoundPlayer__stateIsActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer._onSwitchViewPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Sound and Audio, Battle Logic

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, Damage and Destruction

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_PoiSNSoundPlayer__POI_CAPTURE_BLOCKED", 
    "_PoiSNSoundPlayer__POI_CAPTURE_TIMER_SHOWN", 
    "_PoiSNSoundPlayer__isBlocked", 
    "_PoiSNSoundPlayer__isCapturing", 
    "_PoiSNSoundPlayer__setState", 
    "_onVehicleStateUpdated"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer._PoiSNSoundPlayer__isBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer._PoiSNSoundPlayer__isCapturing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer._PoiSNSoundPlayer__setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiVehicleState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BLOCKED", 
    "CAPTURING", 
    "DEFAULT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiVehicleState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiVehicleState"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_PreDeactivationParams(soundName, timeDelta)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "soundName", 
    "timeDelta"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _PreDeactivationParams object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _PreDeactivationParams object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams.soundName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams.timeDelta

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_PrebattleSoundPlayer__CONFIRM_VEHICLE_SELECTION", 
    "_PrebattleSoundPlayer__onSelectionConfirmed", 
    "_PrebattleSoundPlayer__sessionProvider", 
    "_onBattleStarted", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer._PrebattleSoundPlayer__onSelectionConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer._onBattleStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._RoleSkillSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_RoleSkillSoundPlayer__EQUIPMENT_LEVEL_UP", 
    "_RoleSkillSoundPlayer__onRoleEquipmentStateChanged", 
    "_RoleSkillSoundPlayer__sessionProvider", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Crew and Skills, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._RoleSkillSoundPlayer._RoleSkillSoundPlayer__onRoleEquipmentStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, previousState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._RoleSkillSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, Crew and Skills

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._RoleSkillSoundPlayer._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._RoleSkillSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Crew and Skills, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._RoleSkillSoundPlayer._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._RoleSkillSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Crew and Skills, Equipment and Consumables

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._getPlayerVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._logger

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

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._play2d

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (soundName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._playVehiclePC

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (soundName, soundObjectIndex)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.partial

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

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.reprSlots

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

## Relationships

- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer._onSwitchViewPoint (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer._EquipmentZoneSoundPlayer__checkSource (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer._EquipmentZoneSoundPlayer__stateIsActive (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer._EquipmentZoneSoundPlayer__clearActiveEquipment (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer.destroy (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer._EquipmentZoneSoundPlayer__setZoneState (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer._playSound2D (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer.init (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer._subscribe (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer._unsubscribe (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer.destroy (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds - **IMPORTS** -> WWISE (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._BuffSNSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._BuffSNSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._BuffSNSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.EQUIPMENT_STAGES - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings._make (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.name (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SOUNDS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams.timeDelta (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams._make (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams.soundName (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams._replace (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams._asdict (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayer (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer._onSwitchViewPoint (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer._subscribe (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer._unsubscribe (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtilleryAreaParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Enum - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Enum._member_type_ (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Enum - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Enum._convert (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.dynamic (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.battleCache (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.start (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.exit (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.stop (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.shared (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.invitations (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.getCtx (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.PoiStatus - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.PoiStatus - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.PoiStatus._member_type_ (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayer (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer._subscribe (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer._unsubscribe (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer._onBattleStarted (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer._PrebattleSoundPlayer__onSelectionConfirmed (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo.totalTime (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo._make (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo._replace (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo._asdict (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo.startTime (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo.duration (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo - **DECLARES_PROPERTY** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo.endTime (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.TankSoundObjectsIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController.set_spottedMarker (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController._IlluminationFlareTargetController__onVehicleControlling (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController.onDestroy (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController._IlluminationFlareTargetController__onMarkersManagerMarkersCreated (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController._IlluminationFlareTargetController__update (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Comp7BattleSoundController - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Comp7BattleSoundController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Comp7BattleSoundController.stopControl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Comp7BattleSoundController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Comp7BattleSoundController.startControl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Comp7BattleSoundController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Comp7BattleSoundController._initializeSoundPlayers (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer.delayCallback (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer.destroy (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer.stopCallback (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._RoleSkillSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayer (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._RoleSkillSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._RoleSkillSoundPlayer._RoleSkillSoundPlayer__onRoleEquipmentStateChanged (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._RoleSkillSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._RoleSkillSoundPlayer._subscribe (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._RoleSkillSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._RoleSkillSoundPlayer._unsubscribe (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer._PoiSNSoundPlayer__isCapturing (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer._PoiSNSoundPlayer__setState (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer._PoiSNSoundPlayer__isBlocked (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiVehicleState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiVehicleState - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiVehicleState._member_type_ (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER.getIterator (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER.hasValue (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER.ALL (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER.hasKey (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._EquipmentStateSoundPlayer__onPoiEquipmentUsed (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._EquipmentStateSoundPlayer__clearActiveEquipment (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._unsubscribe (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._EquipmentStateSoundPlayer__play2dFromMappingDelayed (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._onSwitchViewPoint (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer.init (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._subscribe (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._EquipmentStateSoundPlayer__onEquipmentUpdated (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._EquipmentStateSoundPlayer__play2dFromMapping (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer.destroy (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayer (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer._unsubscribe (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer._ArtillerySoundPlayer__onEquipmentAreaCreated (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer.init (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer._subscribe (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer._ArtillerySoundPlayer__updateAttack (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer.destroy (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController._SoundPlayersBattleController__destroyPlayers (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController.getControllerID (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController.startControl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController._startPlayers (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController.stopControl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController._initializeSoundPlayers (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.PoiBlockReasons - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.PoiBlockReasons - **DECLARES_METHOD** -> comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.PoiBlockReasons._member_type_ (Runtime class dictionary)