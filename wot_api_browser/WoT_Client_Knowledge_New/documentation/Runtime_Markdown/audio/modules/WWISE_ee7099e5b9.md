# WWISE

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/WWISE
- **Objects:** 71
- **Updated:** 2026-12-02 10:57:11

## Objects

### WWISE

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/WWISE.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "PySound", 
    "RTPCValue", 
    "SoundObject", 
    "WG_isMSR", 
    "WG_lightSoundRemove", 
    "WG_loadLogin", 
    "WW_addMarkerListener", 
    "WW_eventGlobal", 
    "WW_eventGlobalPos", 
    "WW_eventGlobalSync", 
    "WW_getCameraOriented", 
    "WW_getRTPCValue", 
    "WW_getSound", 
    "WW_getSoundCallback", 
    "WW_getSoundObject", 
    "WW_getSoundPos", 
    "WW_getSystemSpeakersConfig", 
    "WW_getUserSpeakersConfig", 
    "WW_isInitialised", 
    "WW_onMemoryCritical", 
    "WW_playCameraOriented", 
    "WW_prepareMP3", 
    "WW_removeMarkerListener", 
    "WW_setLowQuality", 
    "WW_setMasterVolume", 
    "WW_setRTCPGlobal", 
    "WW_setRTPCBus", 
    "WW_setRealm", 
    "WW_setSoundSystem", 
    "WW_setSpeakersConfig", 
    "WW_setState", 
    "WW_setSwitch", 
    "WW_setUserSpeakersConfig", 
    "WW_soundSystemInfo", 
    "WW_startProfilerCapture", 
    "WW_stopProfilerCapture", 
    "WW_switchDebugMessagesType", 
    "WWsetCameraShift", 
    "_WWISE", 
    "absolute_import", 
    "activateRemapping", 
    "createPlaybackPool", 
    "deactivateRemapping", 
    "enabled", 
    "playSound", 
    "print_function", 
    "setLanguage"
  ]
}

**Additional Topics:** Equipment and Consumables

### WWISE.PySound

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "isPlaying", 
    "matrixProvider", 
    "name", 
    "play", 
    "releaseMatrix", 
    "restart", 
    "setCallback", 
    "setDirection", 
    "setPosition", 
    "setRTPC", 
    "setSwitch", 
    "stop", 
    "unlink", 
    "volume"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Equipment and Consumables

### WWISE.PySound.isPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WWISE.PySound"
}

**Additional Topics:** Equipment and Consumables

### WWISE.PySound.matrixProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "WWISE.PySound"
}

**Additional Topics:** Equipment and Consumables

### WWISE.PySound.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WWISE.PySound"
}

**Additional Topics:** Equipment and Consumables

### WWISE.PySound.play

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

play(self: _WWISE.PySound) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "WWISE.PySound"
}

**Additional Topics:** Equipment and Consumables

### WWISE.PySound.releaseMatrix

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

releaseMatrix(self: _WWISE.PySound) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "WWISE.PySound"
}

**Additional Topics:** Equipment and Consumables

### WWISE.PySound.restart

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

restart(self: _WWISE.PySound) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "WWISE.PySound"
}

**Additional Topics:** Equipment and Consumables

### WWISE.PySound.setCallback

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setCallback(self: _WWISE.PySound, arg0: function) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "WWISE.PySound"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### WWISE.PySound.setDirection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setDirection(self: _WWISE.PySound, arg0: Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "WWISE.PySound"
}

**Additional Topics:** Equipment and Consumables

### WWISE.PySound.setPosition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPosition(self: _WWISE.PySound, arg0: Matrix) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "WWISE.PySound"
}

**Additional Topics:** Equipment and Consumables

### WWISE.PySound.setRTPC

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRTPC(self: _WWISE.PySound, arg0: unicode, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "WWISE.PySound"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### WWISE.PySound.setSwitch

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setSwitch(self: _WWISE.PySound, arg0: unicode, arg1: unicode) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "WWISE.PySound"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### WWISE.PySound.stop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

stop(self: _WWISE.PySound, fadeOut: float = 0.0) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "WWISE.PySound"
}

**Additional Topics:** Equipment and Consumables

### WWISE.PySound.unlink

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

unlink(self: _WWISE.PySound) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "WWISE.PySound"
}

**Additional Topics:** Equipment and Consumables

### WWISE.PySound.volume

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "WWISE.PySound"
}

**Additional Topics:** Equipment and Consumables

### WWISE.RTPCValue

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "set"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Equipment and Consumables

### WWISE.RTPCValue.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: _WWISE.RTPCValue, arg0: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "WWISE.RTPCValue"
}

**Additional Topics:** Equipment and Consumables

### WWISE.SoundObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "isPlaying", 
    "matrixProvider", 
    "name", 
    "play", 
    "setDopplerEffect", 
    "setRTPC", 
    "setSwitch", 
    "stop", 
    "stopAll", 
    "stopDopplerEffect", 
    "volume"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Equipment and Consumables

### WWISE.SoundObject.isPlaying

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isPlaying(self: _WWISE.SoundObject, arg0: unicode) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "WWISE.SoundObject"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### WWISE.SoundObject.matrixProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "WWISE.SoundObject"
}

**Additional Topics:** Equipment and Consumables

### WWISE.SoundObject.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WWISE.SoundObject"
}

**Additional Topics:** Equipment and Consumables

### WWISE.SoundObject.play

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

play(self: _WWISE.SoundObject, arg0: unicode) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "WWISE.SoundObject"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### WWISE.SoundObject.setDopplerEffect

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setDopplerEffect(self: _WWISE.SoundObject, arg0: unicode) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "WWISE.SoundObject"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Localization and Text

### WWISE.SoundObject.setRTPC

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRTPC(self: _WWISE.SoundObject, arg0: unicode, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "WWISE.SoundObject"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### WWISE.SoundObject.setSwitch

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setSwitch(self: _WWISE.SoundObject, arg0: unicode, arg1: unicode) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "WWISE.SoundObject"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### WWISE.SoundObject.stop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

stop(self: _WWISE.SoundObject, arg0: unicode) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "WWISE.SoundObject"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### WWISE.SoundObject.stopAll

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

stopAll(self: _WWISE.SoundObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "WWISE.SoundObject"
}

**Additional Topics:** Equipment and Consumables

### WWISE.SoundObject.stopDopplerEffect

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

stopDopplerEffect(self: _WWISE.SoundObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "WWISE.SoundObject"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### WWISE.SoundObject.volume

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "WWISE.SoundObject"
}

**Additional Topics:** Equipment and Consumables

### WWISE.WG_isMSR

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WG_isMSR() -> bool

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### WWISE.WG_lightSoundRemove

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WG_lightSoundRemove(arg0: int, arg1: int, arg2: int) -> bool

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### WWISE.WG_loadLogin

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WG_loadLogin() -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### WWISE.WW_addMarkerListener

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_addMarkerListener(arg0: object) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### WWISE.WW_eventGlobal

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_eventGlobal(eventId: unicode, checkSoundBankName: unicode = u'') -> bool

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### WWISE.WW_eventGlobalPos

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_eventGlobalPos(arg0: unicode, arg1: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### WWISE.WW_eventGlobalSync

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_eventGlobalSync(arg0: unicode) -> bool

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Localization and Text

### WWISE.WW_getCameraOriented

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_getCameraOriented(arg0: Optional[unicode], arg1: Vector3) -> object

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Equipment and Consumables, Localization and Text

### WWISE.WW_getRTPCValue

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_getRTPCValue(paramName: unicode, PySoundPtr: BW::PySound = None) -> _WWISE.RTPCValue

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### WWISE.WW_getSound

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_getSound(eventId: Optional[unicode] = None, objectId: Optional[unicode] = None, matrixPtr: Math.MatrixProvider, localPos: Vector3) -> object

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### WWISE.WW_getSoundCallback

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_getSoundCallback(arg0: Optional[unicode], arg1: Optional[unicode], arg2: Math.MatrixProvider, arg3: function) -> object

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Localization and Text

### WWISE.WW_getSoundObject

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_getSoundObject(arg0: Optional[unicode], arg1: Math.MatrixProvider, arg2: Vector3, arg3: bool) -> object

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### WWISE.WW_getSoundPos

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_getSoundPos(arg0: Optional[unicode], arg1: Optional[unicode], arg2: Vector3) -> object

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### WWISE.WW_getSystemSpeakersConfig

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_getSystemSpeakersConfig() -> int

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration

### WWISE.WW_getUserSpeakersConfig

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_getUserSpeakersConfig() -> int

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### WWISE.WW_isInitialised

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_isInitialised() -> bool

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### WWISE.WW_onMemoryCritical

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_onMemoryCritical() -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### WWISE.WW_playCameraOriented

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_playCameraOriented(arg0: unicode, arg1: Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Equipment and Consumables, Localization and Text

### WWISE.WW_prepareMP3

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_prepareMP3(arg0: unicode) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### WWISE.WW_removeMarkerListener

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_removeMarkerListener(arg0: object) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### WWISE.WW_setLowQuality

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_setLowQuality(arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### WWISE.WW_setMasterVolume

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_setMasterVolume(arg0: float) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### WWISE.WW_setRTCPGlobal

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_setRTCPGlobal(arg0: unicode, arg1: object) -> bool

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### WWISE.WW_setRTPCBus

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_setRTPCBus(arg0: unicode, arg1: object) -> bool

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### WWISE.WW_setRealm

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_setRealm(arg0: unicode) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### WWISE.WW_setSoundSystem

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_setSoundSystem(arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### WWISE.WW_setSpeakersConfig

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_setSpeakersConfig(arg0: int) -> bool

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### WWISE.WW_setState

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_setState(arg0: unicode, arg1: unicode) -> bool

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### WWISE.WW_setSwitch

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_setSwitch(arg0: unicode, arg1: unicode) -> bool

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### WWISE.WW_setUserSpeakersConfig

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_setUserSpeakersConfig(arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### WWISE.WW_soundSystemInfo

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_soundSystemInfo() -> unicode

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### WWISE.WW_startProfilerCapture

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_startProfilerCapture() -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### WWISE.WW_stopProfilerCapture

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_stopProfilerCapture() -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### WWISE.WW_switchDebugMessagesType

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WW_switchDebugMessagesType(arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### WWISE.WWsetCameraShift

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

WWsetCameraShift(arg0: Math.MatrixProvider) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Equipment and Consumables

### WWISE.activateRemapping

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

activateRemapping(arg0: unicode) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### WWISE.createPlaybackPool

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

createPlaybackPool(arg0: unicode, arg1: int, arg2: float) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### WWISE.deactivateRemapping

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

deactivateRemapping(arg0: unicode) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### WWISE.enabled

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### WWISE.playSound

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

playSound(eventName: unicode, position: Matrix, params: sequence, scriptSwitches: object = None) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### WWISE.setLanguage

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

setLanguage(arg0: unicode) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text, Equipment and Consumables

## Relationships

- WWISE.RTPCValue - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- WWISE.RTPCValue - **DECLARES_METHOD** -> WWISE.RTPCValue.set (Runtime class dictionary)
- WWISE.PySound - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- WWISE.PySound - **DECLARES_PROPERTY** -> WWISE.PySound.volume (Runtime property descriptor)
- WWISE.PySound - **DECLARES_METHOD** -> WWISE.PySound.releaseMatrix (Runtime class dictionary)
- WWISE.PySound - **DECLARES_METHOD** -> WWISE.PySound.play (Runtime class dictionary)
- WWISE.PySound - **DECLARES_PROPERTY** -> WWISE.PySound.isPlaying (Runtime property descriptor)
- WWISE.PySound - **DECLARES_PROPERTY** -> WWISE.PySound.name (Runtime property descriptor)
- WWISE.PySound - **DECLARES_METHOD** -> WWISE.PySound.setRTPC (Runtime class dictionary)
- WWISE.PySound - **DECLARES_METHOD** -> WWISE.PySound.setDirection (Runtime class dictionary)
- WWISE.PySound - **DECLARES_PROPERTY** -> WWISE.PySound.matrixProvider (Runtime property descriptor)
- WWISE.PySound - **DECLARES_METHOD** -> WWISE.PySound.stop (Runtime class dictionary)
- WWISE.PySound - **DECLARES_METHOD** -> WWISE.PySound.setCallback (Runtime class dictionary)
- WWISE.PySound - **DECLARES_METHOD** -> WWISE.PySound.setPosition (Runtime class dictionary)
- WWISE.PySound - **DECLARES_METHOD** -> WWISE.PySound.unlink (Runtime class dictionary)
- WWISE.PySound - **DECLARES_METHOD** -> WWISE.PySound.setSwitch (Runtime class dictionary)
- WWISE.PySound - **DECLARES_METHOD** -> WWISE.PySound.restart (Runtime class dictionary)
- WWISE.SoundObject - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- WWISE.SoundObject - **DECLARES_PROPERTY** -> WWISE.SoundObject.volume (Runtime property descriptor)
- WWISE.SoundObject - **DECLARES_PROPERTY** -> WWISE.SoundObject.name (Runtime property descriptor)
- WWISE.SoundObject - **DECLARES_METHOD** -> WWISE.SoundObject.setRTPC (Runtime class dictionary)
- WWISE.SoundObject - **DECLARES_METHOD** -> WWISE.SoundObject.setDopplerEffect (Runtime class dictionary)
- WWISE.SoundObject - **DECLARES_PROPERTY** -> WWISE.SoundObject.matrixProvider (Runtime property descriptor)
- WWISE.SoundObject - **DECLARES_METHOD** -> WWISE.SoundObject.stop (Runtime class dictionary)
- WWISE.SoundObject - **DECLARES_METHOD** -> WWISE.SoundObject.play (Runtime class dictionary)
- WWISE.SoundObject - **DECLARES_METHOD** -> WWISE.SoundObject.stopDopplerEffect (Runtime class dictionary)
- WWISE.SoundObject - **DECLARES_METHOD** -> WWISE.SoundObject.isPlaying (Runtime class dictionary)
- WWISE.SoundObject - **DECLARES_METHOD** -> WWISE.SoundObject.setSwitch (Runtime class dictionary)
- WWISE.SoundObject - **DECLARES_METHOD** -> WWISE.SoundObject.stopAll (Runtime class dictionary)
- WWISE - **IMPORTS** -> _WWISE (Runtime module namespace reference)