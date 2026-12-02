# SoundGroups

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/SoundGroups
- **Objects:** 109
- **Updated:** 2026-12-02 10:57:05

## Objects

### SoundGroups

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/SoundGroups.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "BigWorld", 
    "CREW_GENDER_SWITCHES", 
    "CUSTOM_MP3_EVENTS", 
    "DEBUG_TRACE_EFFECTLIST", 
    "DEBUG_TRACE_SOUND", 
    "DEBUG_TRACE_STACK", 
    "DSP_LOWPASS_HI", 
    "DSP_LOWPASS_LOW", 
    "DSP_SEEKSPEED", 
    "ENABLE_ENGINE_N_TRACKS", 
    "ENABLE_LS", 
    "Event", 
    "GuiGlobalSpaceID", 
    "IAppLoader", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "MASTER_VOLUME_DEFAULT", 
    "MusicControllerWWISE", 
    "PlayerEvents", 
    "ResMgr", 
    "SOUND_ENABLE_STATUS_DEFAULT", 
    "SOUND_ENABLE_STATUS_VALUES", 
    "Settings", 
    "SoftException", 
    "SoundGroups", 
    "SoundModes", 
    "TankPartNames", 
    "WWISE", 
    "Windowing", 
    "absolute_import", 
    "dependency", 
    "g_instance", 
    "g_replayEvents", 
    "i18n", 
    "lrange", 
    "total_ordering", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.CREW_GENDER_SWITCHES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DEFAULT", 
    "FEMALE", 
    "GENDER_ALL", 
    "GROUP", 
    "MALE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### SoundGroups.DEBUG_TRACE_EFFECTLIST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Logging and Diagnostics

### SoundGroups.DEBUG_TRACE_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### SoundGroups.DEBUG_TRACE_STACK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### SoundGroups.DSP_LOWPASS_HI

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

20000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.DSP_LOWPASS_LOW

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

7000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.DSP_SEEKSPEED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

200000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### SoundGroups.ENABLE_ENGINE_N_TRACKS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### SoundGroups.ENABLE_LS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.GuiGlobalSpaceID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLE", 
    "BATTLE_LOADING", 
    "LOBBY", 
    "LOGIN", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables

### SoundGroups.IAppLoader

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### SoundGroups.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### SoundGroups.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### SoundGroups.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### SoundGroups.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### SoundGroups.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### SoundGroups.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables

### SoundGroups.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### SoundGroups.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### SoundGroups.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### SoundGroups.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### SoundGroups.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### SoundGroups.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### SoundGroups.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables

### SoundGroups.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### SoundGroups.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### SoundGroups.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### SoundGroups.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### SoundGroups.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### SoundGroups.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### SoundGroups.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### SoundGroups.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### SoundGroups.MASTER_VOLUME_DEFAULT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SOUND_ENABLE_STATUS_DEFAULT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### SoundGroups.SoundGroups

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "WWgetSound", 
    "WWgetSoundCallback", 
    "WWgetSoundObject", 
    "WWgetSoundPos", 
    "_SoundGroups__onCameraChanged", 
    "_SoundGroups__onGUISpaceEntered", 
    "_SoundGroups__onReplayMute", 
    "_SoundGroups__onWindowAccessibilityChanged", 
    "applyPreferences", 
    "changePlayMode", 
    "destroy", 
    "enableAmbientAndMusic", 
    "enableArenaSounds", 
    "enableEverythingExceptGui", 
    "enableLobbySounds", 
    "enableVoiceSounds", 
    "getCameraOriented", 
    "getEnableStatus", 
    "getMasterVolume", 
    "getSound2D", 
    "getSound3D", 
    "getVolume", 
    "muffleWWISEVolume", 
    "onAvatarReady", 
    "onMusicVolumeChanged", 
    "onVolumeChanged", 
    "playCameraOriented", 
    "playSafeSound2D", 
    "playSound2D", 
    "playSoundPos", 
    "playStinger", 
    "playTrack", 
    "preloadSoundGroups", 
    "prepareMP3", 
    "restoreWWISEVolume", 
    "savePreferences", 
    "setEnableStatus", 
    "setGlobalRTPC", 
    "setMasterVolume", 
    "setState", 
    "setSwitch", 
    "setVolume", 
    "soundModes", 
    "startListeningGUISpaceChanges", 
    "stopListeningGUISpaceChanges", 
    "unloadAll"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.WWgetSound

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.WWgetSoundCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, objectName, matrix, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### SoundGroups.SoundGroups.WWgetSoundObject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.WWgetSoundPos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, objectName, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups._SoundGroups__onCameraChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Camera and View, Equipment and Consumables

### SoundGroups.SoundGroups._SoundGroups__onGUISpaceEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups._SoundGroups__onReplayMute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mute)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### SoundGroups.SoundGroups._SoundGroups__onWindowAccessibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAccessible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SoundGroups.SoundGroups.applyPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.changePlayMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### SoundGroups.SoundGroups.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### SoundGroups.SoundGroups.enableAmbientAndMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.enableArenaSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### SoundGroups.SoundGroups.enableEverythingExceptGui

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.enableLobbySounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.enableVoiceSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.getCameraOriented

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Camera and View, Equipment and Consumables

### SoundGroups.SoundGroups.getEnableStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.getMasterVolume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.getSound2D

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.getSound3D

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, node, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.getVolume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, categoryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.muffleWWISEVolume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### SoundGroups.SoundGroups.onMusicVolumeChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.onVolumeChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.playCameraOriented

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Camera and View, Equipment and Consumables

### SoundGroups.SoundGroups.playSafeSound2D

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.playSound2D

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.playSoundPos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.playStinger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.playTrack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### SoundGroups.SoundGroups.preloadSoundGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.prepareMP3

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.restoreWWISEVolume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### SoundGroups.SoundGroups.savePreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.setEnableStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.setGlobalRTPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rtpcName, rtpcValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.setMasterVolume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, volume)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateName, stateValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.setSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, group, switch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.setVolume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.soundModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### SoundGroups.SoundGroups.startListeningGUISpaceChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.stopListeningGUISpaceChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundGroups.unloadAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.SoundModes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "DEFAULT_MODE_NAME", 
    "DEFAULT_NATION", 
    "MEDIA_PATH", 
    "NationalPresetDesc", 
    "SoundModeDesc", 
    "_SoundModes__MODES_FILENAME", 
    "_SoundModes__MODES_FOLDER", 
    "_SoundModes__readNationalPresets", 
    "_SoundModes__readSoundModesConfig", 
    "_SoundModes__setMode", 
    "currentMode", 
    "currentNationalPreset", 
    "modes", 
    "nationToSoundModeMapping", 
    "nationalPresets", 
    "setCurrentNation", 
    "setMode", 
    "setNationalMapping", 
    "setNationalMappingByMode", 
    "setNationalMappingByPreset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### SoundGroups.SoundModes.NationalPresetDesc

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundModes"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### SoundGroups.SoundModes.SoundModeDesc

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundModes"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### SoundGroups.SoundModes._SoundModes__readNationalPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundModes"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### SoundGroups.SoundModes._SoundModes__readSoundModesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootSection, mainNationalPresets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundModes"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### SoundGroups.SoundModes._SoundModes__setMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundModes"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### SoundGroups.SoundModes.currentMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SoundGroups.SoundModes"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### SoundGroups.SoundModes.currentNationalPreset

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SoundGroups.SoundModes"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### SoundGroups.SoundModes.modes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SoundGroups.SoundModes"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### SoundGroups.SoundModes.nationToSoundModeMapping

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SoundGroups.SoundModes"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### SoundGroups.SoundModes.nationalPresets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SoundGroups.SoundModes"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### SoundGroups.SoundModes.setCurrentNation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundModes"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### SoundGroups.SoundModes.setMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundModes"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### SoundGroups.SoundModes.setNationalMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationToSoundModeMapping)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundModes"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### SoundGroups.SoundModes.setNationalMappingByMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundModes"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### SoundGroups.SoundModes.setNationalMappingByPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presetName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.SoundModes"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### SoundGroups.TankPartNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### SoundGroups.TankPartNames.getActualNodeNameByPartName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.TankPartNames"
}

**Additional Topics:** Equipment and Consumables, Vehicles, XML and Game Configuration

### SoundGroups.TankPartNames.getIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SoundGroups.TankPartNames"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### SoundGroups.g_instance

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "_SoundGroups__viewPlayModeParam", 
      "type": "_WWISE.RTPCValue"
    }, 
    {
      "name": "_SoundGroups__masterVolume", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_SoundGroups__activeStingerPriority", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_SoundGroups__spaceID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SoundGroups__muffledByReplay", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_SoundGroups__handleInside", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_SoundGroups__muffledVolume", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_SoundGroups__categories", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_SoundGroups__activeStinger", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_SoundGroups__enableStatus", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SoundGroups__muffled", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_SoundGroups__activeTrack", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_SoundGroups__volumeByCategory", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_SoundGroups__handleOutside", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_SoundGroups__soundModes", 
      "type": "SoundGroups.SoundModes"
    }
  ], 
  "class": "SoundGroups.SoundGroups"
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.g_replayEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "_ReplayEvents__isLastWarpRewind", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onPlaybackSpeedChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isRecording", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpFinish", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPause", 
      "type": "Event.Event"
    }, 
    {
      "name": "onWatcherNotify", 
      "type": "Event.Event"
    }, 
    {
      "name": "onMuteSound", 
      "type": "Event.Event"
    }, 
    {
      "name": "onReplayTerminated", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_ReplayEvents__isPlaying", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpStart", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReplayEvents._ReplayEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Replays and Battle Recording

### SoundGroups.lrange

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### SoundGroups.total_ordering

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### SoundGroups.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### SoundGroups.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- SoundGroups - **IMPORTS** -> Settings (Runtime module namespace reference)
- SoundGroups - **IMPORTS** -> WWISE (Runtime module namespace reference)
- SoundGroups - **IMPORTS** -> MusicControllerWWISE (Runtime module namespace reference)
- SoundGroups - **IMPORTS** -> PlayerEvents (Runtime module namespace reference)
- SoundGroups.SoundModes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SoundGroups.SoundModes - **DECLARES_METHOD** -> SoundGroups.SoundModes._SoundModes__readNationalPresets (Runtime class dictionary)
- SoundGroups.SoundModes - **DECLARES_METHOD** -> SoundGroups.SoundModes.setNationalMapping (Runtime class dictionary)
- SoundGroups.SoundModes - **DECLARES_PROPERTY** -> SoundGroups.SoundModes.currentMode (Runtime property descriptor)
- SoundGroups.SoundModes - **DECLARES_METHOD** -> SoundGroups.SoundModes._SoundModes__setMode (Runtime class dictionary)
- SoundGroups.SoundModes - **DECLARES_METHOD** -> SoundGroups.SoundModes.NationalPresetDesc (Runtime class dictionary)
- SoundGroups.SoundModes - **DECLARES_METHOD** -> SoundGroups.SoundModes.setNationalMappingByMode (Runtime class dictionary)
- SoundGroups.SoundModes - **DECLARES_METHOD** -> SoundGroups.SoundModes.setMode (Runtime class dictionary)
- SoundGroups.SoundModes - **DECLARES_PROPERTY** -> SoundGroups.SoundModes.currentNationalPreset (Runtime property descriptor)
- SoundGroups.SoundModes - **DECLARES_PROPERTY** -> SoundGroups.SoundModes.nationToSoundModeMapping (Runtime property descriptor)
- SoundGroups.SoundModes - **DECLARES_PROPERTY** -> SoundGroups.SoundModes.modes (Runtime property descriptor)
- SoundGroups.SoundModes - **DECLARES_METHOD** -> SoundGroups.SoundModes.setCurrentNation (Runtime class dictionary)
- SoundGroups.SoundModes - **DECLARES_METHOD** -> SoundGroups.SoundModes.setNationalMappingByPreset (Runtime class dictionary)
- SoundGroups.SoundModes - **DECLARES_METHOD** -> SoundGroups.SoundModes.SoundModeDesc (Runtime class dictionary)
- SoundGroups.SoundModes - **DECLARES_PROPERTY** -> SoundGroups.SoundModes.nationalPresets (Runtime property descriptor)
- SoundGroups.SoundModes - **DECLARES_METHOD** -> SoundGroups.SoundModes._SoundModes__readSoundModesConfig (Runtime class dictionary)
- SoundGroups.SoundGroups - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.startListeningGUISpaceChanges (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.getVolume (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.setMasterVolume (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.stopListeningGUISpaceChanges (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.enableArenaSounds (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups._SoundGroups__onGUISpaceEntered (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.getSound3D (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.playCameraOriented (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.getMasterVolume (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.setState (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.restoreWWISEVolume (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.changePlayMode (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_PROPERTY** -> SoundGroups.SoundGroups.soundModes (Runtime property descriptor)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.onAvatarReady (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.setEnableStatus (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.playSound2D (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.enableVoiceSounds (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.muffleWWISEVolume (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.applyPreferences (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.onMusicVolumeChanged (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.destroy (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.WWgetSoundCallback (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.setVolume (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.WWgetSoundObject (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.playSoundPos (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.playTrack (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.playSafeSound2D (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups._SoundGroups__onReplayMute (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups._SoundGroups__onCameraChanged (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.getEnableStatus (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.playStinger (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.getCameraOriented (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.setSwitch (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.unloadAll (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.preloadSoundGroups (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.savePreferences (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.WWgetSound (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.onVolumeChanged (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.getSound2D (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.WWgetSoundPos (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.enableAmbientAndMusic (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.enableEverythingExceptGui (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.prepareMP3 (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups._SoundGroups__onWindowAccessibilityChanged (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.setGlobalRTPC (Runtime class dictionary)
- SoundGroups.SoundGroups - **DECLARES_METHOD** -> SoundGroups.SoundGroups.enableLobbySounds (Runtime class dictionary)
- SoundGroups - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- SoundGroups.GuiGlobalSpaceID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SoundGroups - **IMPORTS** -> Windowing (Runtime module namespace reference)
- SoundGroups.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- SoundGroups.CREW_GENDER_SWITCHES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SoundGroups - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- SoundGroups - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- SoundGroups - **EXPOSES_RUNTIME_INSTANCE** -> SoundGroups.SoundGroups (Instance found in module global namespace)
- SoundGroups - **EXPOSES_RUNTIME_INSTANCE** -> ReplayEvents._ReplayEvents (Instance found in module global namespace)
- SoundGroups.TankPartNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SoundGroups.TankPartNames - **DECLARES_METHOD** -> SoundGroups.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- SoundGroups.TankPartNames - **DECLARES_METHOD** -> SoundGroups.TankPartNames.getIdx (Runtime class dictionary)
- SoundGroups.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SoundGroups.IAppLoader - **DECLARES_METHOD** -> SoundGroups.IAppLoader.changeSpace (Runtime class dictionary)
- SoundGroups.IAppLoader - **DECLARES_METHOD** -> SoundGroups.IAppLoader.getWaitingWorker (Runtime class dictionary)
- SoundGroups.IAppLoader - **DECLARES_METHOD** -> SoundGroups.IAppLoader.createBattle (Runtime class dictionary)
- SoundGroups.IAppLoader - **DECLARES_METHOD** -> SoundGroups.IAppLoader.switchAccountEntity (Runtime class dictionary)
- SoundGroups.IAppLoader - **DECLARES_METHOD** -> SoundGroups.IAppLoader.attachCursor (Runtime class dictionary)
- SoundGroups.IAppLoader - **DECLARES_METHOD** -> SoundGroups.IAppLoader.getAppStateID (Runtime class dictionary)
- SoundGroups.IAppLoader - **DECLARES_METHOD** -> SoundGroups.IAppLoader.fini (Runtime class dictionary)
- SoundGroups.IAppLoader - **DECLARES_METHOD** -> SoundGroups.IAppLoader.createLobby (Runtime class dictionary)
- SoundGroups.IAppLoader - **DECLARES_METHOD** -> SoundGroups.IAppLoader.detachCursor (Runtime class dictionary)
- SoundGroups.IAppLoader - **DECLARES_METHOD** -> SoundGroups.IAppLoader.showLobby (Runtime class dictionary)
- SoundGroups.IAppLoader - **DECLARES_METHOD** -> SoundGroups.IAppLoader.getSpaceID (Runtime class dictionary)
- SoundGroups.IAppLoader - **DECLARES_METHOD** -> SoundGroups.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- SoundGroups.IAppLoader - **DECLARES_METHOD** -> SoundGroups.IAppLoader.syncCursor (Runtime class dictionary)
- SoundGroups.IAppLoader - **DECLARES_METHOD** -> SoundGroups.IAppLoader.destroyLobby (Runtime class dictionary)
- SoundGroups.IAppLoader - **DECLARES_METHOD** -> SoundGroups.IAppLoader.getDefBattleApp (Runtime class dictionary)
- SoundGroups.IAppLoader - **DECLARES_METHOD** -> SoundGroups.IAppLoader.init (Runtime class dictionary)
- SoundGroups.IAppLoader - **DECLARES_METHOD** -> SoundGroups.IAppLoader.getApp (Runtime class dictionary)
- SoundGroups.IAppLoader - **DECLARES_METHOD** -> SoundGroups.IAppLoader.handleKey (Runtime class dictionary)
- SoundGroups.IAppLoader - **DECLARES_METHOD** -> SoundGroups.IAppLoader.destroyBattle (Runtime class dictionary)
- SoundGroups - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- SoundGroups - **IMPORTS** -> Event (Runtime module namespace reference)