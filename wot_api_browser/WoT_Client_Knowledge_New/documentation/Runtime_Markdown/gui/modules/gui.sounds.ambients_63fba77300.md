# gui.sounds.ambients

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.sounds.ambients
- **Objects:** 232
- **Updated:** 2026-12-02 11:17:37

## Objects

### gui.sounds.ambients

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/sounds/ambients.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 56, 
  "attribute_names": [
    "BattleLoadingSpaceEnv", 
    "BattleMattersSoundEnv", 
    "BattleQueueEnv", 
    "BattleResultsEnv", 
    "BattleSpaceEnv", 
    "EmptySound", 
    "EmptySpaceEnv", 
    "Event", 
    "GuiAmbientsCtrl", 
    "GuiGlobalSpaceID", 
    "HangarOverlayEnv", 
    "IAppLoader", 
    "IArenaPeriodController", 
    "IBattleSessionProvider", 
    "IGuiLoader", 
    "IHangarSpace", 
    "LobbySpaceEnv", 
    "LobbySubViewEnv", 
    "LoginSpaceEnv", 
    "MarathonPageSoundEnv", 
    "MissionsCategoriesSoundEnv", 
    "MissionsEventsSoundEnv", 
    "MissionsPremiumSoundEnv", 
    "ModalWindowEnv", 
    "NoAmbient", 
    "NoMusic", 
    "Notifiable", 
    "PLAYING_SOUND_CHECK_PERIOD", 
    "POP_UP_CRITERIA", 
    "PeriodicNotifier", 
    "SOUND_DEBUG", 
    "ShopEnv", 
    "SoundEnv", 
    "SoundEvent", 
    "SoundFilters", 
    "ViewStatus", 
    "WinStatus", 
    "WindowFlags", 
    "WindowLayer", 
    "WindowViewMeta", 
    "_MC", 
    "_PERIOD", 
    "_getGFViewSoundEnv", 
    "_getViewSoundEnv", 
    "defaultdict", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "sf_lobby", 
    "snd_filters"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.BattleLoadingSpaceEnv

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.sounds.ambients.BattleMattersSoundEnv

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.sounds.ambients.BattleQueueEnv

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### gui.sounds.ambients.BattleResultsEnv

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_clearMusicEvent", 
    "_getLastWinStatus", 
    "_onMusicFinished", 
    "_sounds", 
    "sessionProvider", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.sounds.ambients.BattleResultsEnv._clearMusicEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.BattleResultsEnv"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.sounds.ambients.BattleResultsEnv._getLastWinStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.BattleResultsEnv"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.sounds.ambients.BattleResultsEnv._onMusicFinished

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.BattleResultsEnv"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.sounds.ambients.BattleResultsEnv.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.BattleResultsEnv"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.sounds.ambients.BattleResultsEnv.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.BattleResultsEnv"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.sounds.ambients.BattleSpaceEnv

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_setAfterBattleAmbient", 
    "_setBattleAmbient", 
    "_updateBattleAmbient", 
    "invalidatePeriodInfo", 
    "sessionProvider", 
    "setPeriodInfo", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.sounds.ambients.SoundEnv", 
    "gui.battle_control.arena_info.interfaces.IArenaPeriodController"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.sounds.ambients.BattleSpaceEnv._setAfterBattleAmbient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.BattleSpaceEnv"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.sounds.ambients.BattleSpaceEnv._setBattleAmbient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.BattleSpaceEnv"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.sounds.ambients.BattleSpaceEnv._updateBattleAmbient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.BattleSpaceEnv"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.sounds.ambients.BattleSpaceEnv.invalidatePeriodInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, length, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.BattleSpaceEnv"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Security and Validation

### gui.sounds.ambients.BattleSpaceEnv.setPeriodInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, length, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.BattleSpaceEnv"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.sounds.ambients.BattleSpaceEnv.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.BattleSpaceEnv"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.sounds.ambients.BattleSpaceEnv.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.BattleSpaceEnv"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.sounds.ambients.EmptySound

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "isPlaying", 
    "setParam", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.sounds.ambients.SoundEvent"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.EmptySound.isPlaying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.EmptySound"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.EmptySound.setParam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.EmptySound"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.EmptySound.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.EmptySound"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.EmptySound.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.EmptySound"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.EmptySpaceEnv

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### gui.sounds.ambients.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.Event"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### gui.sounds.ambients.GuiAmbientsCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_GuiAmbientsCtrl__onAmbientChanged", 
    "_GuiAmbientsCtrl__onEnvChangeRequested", 
    "_GuiAmbientsCtrl__onGUISpaceEntered", 
    "_GuiAmbientsCtrl__onGUISpaceLeft", 
    "_GuiAmbientsCtrl__onSpaceChanged", 
    "_GuiAmbientsCtrl__onViewDisposed", 
    "_GuiAmbientsCtrl__onViewLoaded", 
    "_GuiAmbientsCtrl__onWindowStatusChanged", 
    "_GuiAmbientsCtrl__registerGFSoundEnv", 
    "_GuiAmbientsCtrl__registerScaleformSoundEnv", 
    "_GuiAmbientsCtrl__removeGFSoundEnv", 
    "_GuiAmbientsCtrl__removeScaleformSoundEnv", 
    "_buildSoundEnv", 
    "_clearSoundEnv", 
    "_restartSounds", 
    "_spaces", 
    "app", 
    "appLoader", 
    "fini", 
    "guiLoader", 
    "hangarSpace", 
    "init", 
    "setEnvForSpace", 
    "start", 
    "stop", 
    "stopAllSounds"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onAmbientChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ambient)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onEnvChangeRequested

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onGUISpaceEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onGUISpaceLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onSpaceChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onViewDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Platform and System Integration

### gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__registerGFSoundEnv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__registerScaleformSoundEnv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__removeGFSoundEnv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__removeScaleformSoundEnv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, uniqueName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.GuiAmbientsCtrl._buildSoundEnv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundEnvClass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.GuiAmbientsCtrl._clearSoundEnv

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.GuiAmbientsCtrl._restartSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.GuiAmbientsCtrl.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.GuiAmbientsCtrl.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.GuiAmbientsCtrl.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.GuiAmbientsCtrl.setEnvForSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID, newEnv)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.GuiAmbientsCtrl.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.GuiAmbientsCtrl.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.GuiAmbientsCtrl.stopAllSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.GuiGlobalSpaceID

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

**Additional Topics:** Sound and Audio, BigWorld Engine, Equipment and Consumables

### gui.sounds.ambients.HangarOverlayEnv

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage

### gui.sounds.ambients.IAppLoader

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

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.sounds.ambients.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IAppLoader"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.sounds.ambients.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IAppLoader"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.sounds.ambients.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IAppLoader"
}

**Additional Topics:** Sound and Audio, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.sounds.ambients.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IAppLoader"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.sounds.ambients.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IAppLoader"
}

**Additional Topics:** Sound and Audio, Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.sounds.ambients.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IAppLoader"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.sounds.ambients.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IAppLoader"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.sounds.ambients.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IAppLoader"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.sounds.ambients.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IAppLoader"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.sounds.ambients.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IAppLoader"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.sounds.ambients.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IAppLoader"
}

**Additional Topics:** Sound and Audio, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.sounds.ambients.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IAppLoader"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.sounds.ambients.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IAppLoader"
}

**Additional Topics:** Sound and Audio, BigWorld Engine, Crew and Skills, Equipment and Consumables

### gui.sounds.ambients.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IAppLoader"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.sounds.ambients.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IAppLoader"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.sounds.ambients.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IAppLoader"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.sounds.ambients.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IAppLoader"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.sounds.ambients.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IAppLoader"
}

**Additional Topics:** Sound and Audio, BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.sounds.ambients.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IAppLoader"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.sounds.ambients.IArenaPeriodController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getCtrlScope", 
    "invalidatePeriodInfo", 
    "setPeriodInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.sounds.ambients.IArenaPeriodController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IArenaPeriodController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.sounds.ambients.IArenaPeriodController.invalidatePeriodInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, length, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IArenaPeriodController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.sounds.ambients.IArenaPeriodController.setPeriodInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, length, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IArenaPeriodController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.sounds.ambients.IBattleSessionProvider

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

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.sounds.ambients.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.sounds.ambients.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

### gui.sounds.ambients.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.sounds.ambients.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.sounds.ambients.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.sounds.ambients.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.sounds.ambients.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.sounds.ambients.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.sounds.ambients.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Controls and Input

### gui.sounds.ambients.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Security and Validation

### gui.sounds.ambients.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.sounds.ambients.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Replays and Battle Recording

### gui.sounds.ambients.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.sounds.ambients.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

### gui.sounds.ambients.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

### gui.sounds.ambients.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

### gui.sounds.ambients.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.sounds.ambients.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.sounds.ambients.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.sounds.ambients.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.sounds.ambients.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.sounds.ambients.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.sounds.ambients.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.sounds.ambients.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.sounds.ambients.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.sounds.ambients.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.sounds.ambients.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.sounds.ambients.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.sounds.ambients.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.sounds.ambients.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Visual Effects, Equipment and Consumables

### gui.sounds.ambients.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Ballistics and Shells, Battle Logic, Equipment and Consumables

### gui.sounds.ambients.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.sounds.ambients.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IGuiLoader"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.sounds.ambients.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IGuiLoader"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.sounds.ambients.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IGuiLoader"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.sounds.ambients.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IGuiLoader"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.sounds.ambients.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IGuiLoader"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.sounds.ambients.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IGuiLoader"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.sounds.ambients.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IGuiLoader"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.sounds.ambients.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IGuiLoader"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.sounds.ambients.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IGuiLoader"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.sounds.ambients.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IGuiLoader"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables, Logging and Diagnostics

### gui.sounds.ambients.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IGuiLoader"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.sounds.ambients.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage

### gui.sounds.ambients.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### gui.sounds.ambients.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage

### gui.sounds.ambients.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage

### gui.sounds.ambients.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Entities and Components, Sound and Audio, BigWorld Engine, Equipment and Consumables

### gui.sounds.ambients.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Entities and Components, Sound and Audio, BigWorld Engine, Vehicle Customization, Equipment and Consumables

### gui.sounds.ambients.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage

### gui.sounds.ambients.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage

### gui.sounds.ambients.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage

### gui.sounds.ambients.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.sounds.ambients.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage, Store and Purchases

### gui.sounds.ambients.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage

### gui.sounds.ambients.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.sounds.ambients.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage, Store and Purchases

### gui.sounds.ambients.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage

### gui.sounds.ambients.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.sounds.ambients.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.sounds.ambients.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage

### gui.sounds.ambients.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage

### gui.sounds.ambients.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Sound and Audio, BigWorld Engine, Equipment and Consumables, Hangar and Garage

### gui.sounds.ambients.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage

### gui.sounds.ambients.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage

### gui.sounds.ambients.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, File System and Packages, Hangar and Garage

### gui.sounds.ambients.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.sounds.ambients.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.sounds.ambients.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage

### gui.sounds.ambients.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.sounds.ambients.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.sounds.ambients.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Vehicles, Sound and Audio, Equipment and Consumables, Hangar and Garage

### gui.sounds.ambients.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.sounds.ambients.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Camera and View, Sound and Audio, Entities and Components, Equipment and Consumables

### gui.sounds.ambients.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

**Additional Topics:** Sound and Audio, Detection and Visibility, Equipment and Consumables, Hangar and Garage

### gui.sounds.ambients.LobbySpaceEnv

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_onMusicFinished", 
    "restart", 
    "stop"
  ], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.LobbySpaceEnv._onMusicFinished

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.LobbySpaceEnv"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.LobbySpaceEnv.restart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.LobbySpaceEnv"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.LobbySpaceEnv.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.LobbySpaceEnv"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.LobbySubViewEnv

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.LoginSpaceEnv

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.MarathonPageSoundEnv

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.MissionsCategoriesSoundEnv

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Missions and Objectives

### gui.sounds.ambients.MissionsEventsSoundEnv

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.sounds.ambients.MissionsPremiumSoundEnv

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Missions and Objectives, Store and Purchases

### gui.sounds.ambients.ModalWindowEnv

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.NoAmbient

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "isEmpty", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.sounds.ambients.EmptySound"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.NoAmbient.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.NoAmbient"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.NoAmbient.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.NoAmbient"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.NoAmbient.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.NoAmbient"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.NoMusic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "isEmpty", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.sounds.ambients.EmptySound"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.NoMusic.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.NoMusic"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.NoMusic.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.NoMusic"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.NoMusic.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.NoMusic"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.Notifiable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.Notifiable"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.Notifiable"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.Notifiable"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### gui.sounds.ambients.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.Notifiable"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### gui.sounds.ambients.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.Notifiable"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### gui.sounds.ambients.PLAYING_SOUND_CHECK_PERIOD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.POP_UP_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.PeriodicNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Timers and Scheduling

### gui.sounds.ambients.PeriodicNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.PeriodicNotifier"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication, Timers and Scheduling

### gui.sounds.ambients.SOUND_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Logging and Diagnostics

### gui.sounds.ambients.ShopEnv

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Store and Purchases

### gui.sounds.ambients.SoundEnv

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onChanged", 
    "_setAmbientParam", 
    "_setMusicParam", 
    "getAmbientEvent", 
    "getFilters", 
    "getMusicEvent", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.SoundEnv._onChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.SoundEnv"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.SoundEnv._setAmbientParam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.SoundEnv"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.SoundEnv._setMusicParam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.SoundEnv"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.SoundEnv.getAmbientEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.SoundEnv"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### gui.sounds.ambients.SoundEnv.getFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.SoundEnv"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.SoundEnv.getMusicEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.SoundEnv"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### gui.sounds.ambients.SoundEnv.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.SoundEnv"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.SoundEnv.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.SoundEnv"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.SoundEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_doStop", 
    "_getNotificationDelta", 
    "_onCheckAmbientNotification", 
    "clear", 
    "clearParams", 
    "getID", 
    "isCompleted", 
    "isEmpty", 
    "isPlaying", 
    "setParam", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### gui.sounds.ambients.SoundEvent._doStop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.SoundEvent"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### gui.sounds.ambients.SoundEvent._getNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.SoundEvent"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.sounds.ambients.SoundEvent._onCheckAmbientNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.SoundEvent"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.sounds.ambients.SoundEvent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.SoundEvent"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### gui.sounds.ambients.SoundEvent.clearParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.SoundEvent"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### gui.sounds.ambients.SoundEvent.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.SoundEvent"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### gui.sounds.ambients.SoundEvent.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.SoundEvent"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### gui.sounds.ambients.SoundEvent.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.SoundEvent"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### gui.sounds.ambients.SoundEvent.isPlaying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.SoundEvent"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### gui.sounds.ambients.SoundEvent.setParam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.SoundEvent"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### gui.sounds.ambients.SoundEvent.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.SoundEvent"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### gui.sounds.ambients.SoundEvent.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.SoundEvent"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### gui.sounds.ambients.SoundFilters

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "EMPTY", 
    "FILTERED_HANGAR", 
    "FORT_FILTER", 
    "HANGAR_OVERLAY", 
    "HANGAR_PLACE_TASKS_BATTLE_MATTERS", 
    "HANGAR_PLACE_TASKS_DAILY", 
    "HANGAR_PLACE_TASKS_EVENTS", 
    "HANGAR_PLACE_TASKS_MISSIONS", 
    "MARATHON_FILTER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.ViewStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.WinStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DRAW", 
    "LOSE", 
    "WIN", 
    "empty", 
    "fromWinnerTeam", 
    "getStatus", 
    "isDraw", 
    "isLose", 
    "isValid", 
    "isWin"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.WinStatus.empty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.WinStatus"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.WinStatus.fromWinnerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, winnerTeam, isAlly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.WinStatus"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.WinStatus.getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.WinStatus"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.WinStatus.isDraw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.WinStatus"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.WinStatus.isLose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.WinStatus"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.WinStatus.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.WinStatus"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.WinStatus.isWin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.WinStatus"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.WindowViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "as_getGeometryS", 
    "as_setGeometryS", 
    "onSourceLoaded", 
    "onTryClosing", 
    "onWindowMinimize"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WrapperViewMeta.WrapperViewMeta"
  ]
}

### gui.sounds.ambients.WindowViewMeta.as_getGeometryS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.WindowViewMeta"
}

### gui.sounds.ambients.WindowViewMeta.as_setGeometryS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.WindowViewMeta"
}

### gui.sounds.ambients.WindowViewMeta.onSourceLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.WindowViewMeta"
}

### gui.sounds.ambients.WindowViewMeta.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.WindowViewMeta"
}

### gui.sounds.ambients.WindowViewMeta.onWindowMinimize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.WindowViewMeta"
}

### gui.sounds.ambients._PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients._getGFViewSoundEnv

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewImplAdaptor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients._getViewSoundEnv

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (view)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Equipment and Consumables

### gui.sounds.ambients.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.ambients.defaultdict"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.sounds.ambients.sf_lobby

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

**Additional Topics:** Sound and Audio, Equipment and Consumables

## Relationships

- gui.sounds.ambients.MarathonPageSoundEnv - **INHERITS** -> gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.MissionsEventsSoundEnv - **INHERITS** -> gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.LobbySubViewEnv - **INHERITS** -> gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.WinStatus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.sounds.ambients.WinStatus - **DECLARES_METHOD** -> gui.sounds.ambients.WinStatus.isWin (Runtime class dictionary)
- gui.sounds.ambients.WinStatus - **DECLARES_METHOD** -> gui.sounds.ambients.WinStatus.isDraw (Runtime class dictionary)
- gui.sounds.ambients.WinStatus - **DECLARES_METHOD** -> gui.sounds.ambients.WinStatus.isValid (Runtime class dictionary)
- gui.sounds.ambients.WinStatus - **DECLARES_METHOD** -> gui.sounds.ambients.WinStatus.getStatus (Runtime class dictionary)
- gui.sounds.ambients.WinStatus - **DECLARES_METHOD** -> gui.sounds.ambients.WinStatus.fromWinnerTeam (Runtime class dictionary)
- gui.sounds.ambients.WinStatus - **DECLARES_METHOD** -> gui.sounds.ambients.WinStatus.isLose (Runtime class dictionary)
- gui.sounds.ambients.WinStatus - **DECLARES_METHOD** -> gui.sounds.ambients.WinStatus.empty (Runtime class dictionary)
- gui.sounds.ambients.EmptySpaceEnv - **INHERITS** -> gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.ShopEnv - **INHERITS** -> gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.BattleResultsEnv - **INHERITS** -> gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.BattleResultsEnv - **DECLARES_METHOD** -> gui.sounds.ambients.BattleResultsEnv._clearMusicEvent (Runtime class dictionary)
- gui.sounds.ambients.BattleResultsEnv - **DECLARES_METHOD** -> gui.sounds.ambients.BattleResultsEnv._onMusicFinished (Runtime class dictionary)
- gui.sounds.ambients.BattleResultsEnv - **DECLARES_METHOD** -> gui.sounds.ambients.BattleResultsEnv.stop (Runtime class dictionary)
- gui.sounds.ambients.BattleResultsEnv - **DECLARES_METHOD** -> gui.sounds.ambients.BattleResultsEnv.start (Runtime class dictionary)
- gui.sounds.ambients.BattleResultsEnv - **DECLARES_METHOD** -> gui.sounds.ambients.BattleResultsEnv._getLastWinStatus (Runtime class dictionary)
- gui.sounds.ambients.LoginSpaceEnv - **INHERITS** -> gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.GuiGlobalSpaceID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.sounds.ambients.NoMusic - **INHERITS** -> gui.sounds.ambients.EmptySound (Runtime class __bases__)
- gui.sounds.ambients.NoMusic - **DECLARES_METHOD** -> gui.sounds.ambients.NoMusic.start (Runtime class dictionary)
- gui.sounds.ambients.NoMusic - **DECLARES_METHOD** -> gui.sounds.ambients.NoMusic.isEmpty (Runtime class dictionary)
- gui.sounds.ambients.NoMusic - **DECLARES_METHOD** -> gui.sounds.ambients.NoMusic.stop (Runtime class dictionary)
- gui.sounds.ambients.sf_lobby - **INHERITS** -> gui.app_loader.decorators.app_getter (Runtime class __bases__)
- gui.sounds.ambients.BattleMattersSoundEnv - **INHERITS** -> gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.LobbySpaceEnv - **INHERITS** -> gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.LobbySpaceEnv - **DECLARES_METHOD** -> gui.sounds.ambients.LobbySpaceEnv._onMusicFinished (Runtime class dictionary)
- gui.sounds.ambients.LobbySpaceEnv - **DECLARES_METHOD** -> gui.sounds.ambients.LobbySpaceEnv.stop (Runtime class dictionary)
- gui.sounds.ambients.LobbySpaceEnv - **DECLARES_METHOD** -> gui.sounds.ambients.LobbySpaceEnv.restart (Runtime class dictionary)
- gui.sounds.ambients.POP_UP_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.sounds.ambients.BattleLoadingSpaceEnv - **INHERITS** -> gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.sounds.ambients.IHangarSpace - **DECLARES_METHOD** -> gui.sounds.ambients.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace - **DECLARES_METHOD** -> gui.sounds.ambients.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace - **DECLARES_METHOD** -> gui.sounds.ambients.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace - **DECLARES_METHOD** -> gui.sounds.ambients.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace - **DECLARES_PROPERTY** -> gui.sounds.ambients.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.sounds.ambients.IHangarSpace - **DECLARES_METHOD** -> gui.sounds.ambients.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace - **DECLARES_PROPERTY** -> gui.sounds.ambients.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.sounds.ambients.IHangarSpace - **DECLARES_METHOD** -> gui.sounds.ambients.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace - **DECLARES_METHOD** -> gui.sounds.ambients.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace - **DECLARES_PROPERTY** -> gui.sounds.ambients.IHangarSpace.space (Runtime property descriptor)
- gui.sounds.ambients.IHangarSpace - **DECLARES_METHOD** -> gui.sounds.ambients.IHangarSpace.init (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace - **DECLARES_METHOD** -> gui.sounds.ambients.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace - **DECLARES_METHOD** -> gui.sounds.ambients.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace - **DECLARES_METHOD** -> gui.sounds.ambients.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace - **DECLARES_METHOD** -> gui.sounds.ambients.IHangarSpace.destroy (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace - **DECLARES_METHOD** -> gui.sounds.ambients.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace - **DECLARES_PROPERTY** -> gui.sounds.ambients.IHangarSpace.isPremium (Runtime property descriptor)
- gui.sounds.ambients.IHangarSpace - **DECLARES_PROPERTY** -> gui.sounds.ambients.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.sounds.ambients.IHangarSpace - **DECLARES_PROPERTY** -> gui.sounds.ambients.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.sounds.ambients.IHangarSpace - **DECLARES_PROPERTY** -> gui.sounds.ambients.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.sounds.ambients.IHangarSpace - **DECLARES_METHOD** -> gui.sounds.ambients.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace - **DECLARES_PROPERTY** -> gui.sounds.ambients.IHangarSpace.spaceID (Runtime property descriptor)
- gui.sounds.ambients.IHangarSpace - **DECLARES_PROPERTY** -> gui.sounds.ambients.IHangarSpace.spacePath (Runtime property descriptor)
- gui.sounds.ambients.IHangarSpace - **DECLARES_METHOD** -> gui.sounds.ambients.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace - **DECLARES_METHOD** -> gui.sounds.ambients.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace - **DECLARES_METHOD** -> gui.sounds.ambients.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace - **DECLARES_METHOD** -> gui.sounds.ambients.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace - **DECLARES_METHOD** -> gui.sounds.ambients.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace - **DECLARES_PROPERTY** -> gui.sounds.ambients.IHangarSpace.inited (Runtime property descriptor)
- gui.sounds.ambients.IHangarSpace - **DECLARES_PROPERTY** -> gui.sounds.ambients.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.sounds.ambients.IHangarSpace - **DECLARES_METHOD** -> gui.sounds.ambients.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.sounds.ambients.HangarOverlayEnv - **INHERITS** -> gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.NoAmbient - **INHERITS** -> gui.sounds.ambients.EmptySound (Runtime class __bases__)
- gui.sounds.ambients.NoAmbient - **DECLARES_METHOD** -> gui.sounds.ambients.NoAmbient.start (Runtime class dictionary)
- gui.sounds.ambients.NoAmbient - **DECLARES_METHOD** -> gui.sounds.ambients.NoAmbient.isEmpty (Runtime class dictionary)
- gui.sounds.ambients.NoAmbient - **DECLARES_METHOD** -> gui.sounds.ambients.NoAmbient.stop (Runtime class dictionary)
- gui.sounds.ambients.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.sounds.ambients.defaultdict - **DECLARES_METHOD** -> gui.sounds.ambients.defaultdict.copy (Runtime class dictionary)
- gui.sounds.ambients.MissionsCategoriesSoundEnv - **INHERITS** -> gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.sounds.ambients.ModalWindowEnv - **INHERITS** -> gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.sounds.ambients.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.sounds.ambients.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.sounds.ambients.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.start (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.sounds.ambients.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.sounds.ambients.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.sounds.ambients.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider - **DECLARES_METHOD** -> gui.sounds.ambients.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.sounds.ambients.IArenaPeriodController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- gui.sounds.ambients.IArenaPeriodController - **DECLARES_METHOD** -> gui.sounds.ambients.IArenaPeriodController.getCtrlScope (Runtime class dictionary)
- gui.sounds.ambients.IArenaPeriodController - **DECLARES_METHOD** -> gui.sounds.ambients.IArenaPeriodController.invalidatePeriodInfo (Runtime class dictionary)
- gui.sounds.ambients.IArenaPeriodController - **DECLARES_METHOD** -> gui.sounds.ambients.IArenaPeriodController.setPeriodInfo (Runtime class dictionary)
- gui.sounds.ambients.SoundEvent - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.sounds.ambients.SoundEvent - **DECLARES_METHOD** -> gui.sounds.ambients.SoundEvent.isCompleted (Runtime class dictionary)
- gui.sounds.ambients.SoundEvent - **DECLARES_METHOD** -> gui.sounds.ambients.SoundEvent.setParam (Runtime class dictionary)
- gui.sounds.ambients.SoundEvent - **DECLARES_METHOD** -> gui.sounds.ambients.SoundEvent._doStop (Runtime class dictionary)
- gui.sounds.ambients.SoundEvent - **DECLARES_METHOD** -> gui.sounds.ambients.SoundEvent.stop (Runtime class dictionary)
- gui.sounds.ambients.SoundEvent - **DECLARES_METHOD** -> gui.sounds.ambients.SoundEvent.getID (Runtime class dictionary)
- gui.sounds.ambients.SoundEvent - **DECLARES_METHOD** -> gui.sounds.ambients.SoundEvent.isPlaying (Runtime class dictionary)
- gui.sounds.ambients.SoundEvent - **DECLARES_METHOD** -> gui.sounds.ambients.SoundEvent.clearParams (Runtime class dictionary)
- gui.sounds.ambients.SoundEvent - **DECLARES_METHOD** -> gui.sounds.ambients.SoundEvent.clear (Runtime class dictionary)
- gui.sounds.ambients.SoundEvent - **DECLARES_METHOD** -> gui.sounds.ambients.SoundEvent._onCheckAmbientNotification (Runtime class dictionary)
- gui.sounds.ambients.SoundEvent - **DECLARES_METHOD** -> gui.sounds.ambients.SoundEvent.start (Runtime class dictionary)
- gui.sounds.ambients.SoundEvent - **DECLARES_METHOD** -> gui.sounds.ambients.SoundEvent.isEmpty (Runtime class dictionary)
- gui.sounds.ambients.SoundEvent - **DECLARES_METHOD** -> gui.sounds.ambients.SoundEvent._getNotificationDelta (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.sounds.ambients.IAppLoader - **DECLARES_METHOD** -> gui.sounds.ambients.IAppLoader.changeSpace (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader - **DECLARES_METHOD** -> gui.sounds.ambients.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader - **DECLARES_METHOD** -> gui.sounds.ambients.IAppLoader.createBattle (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader - **DECLARES_METHOD** -> gui.sounds.ambients.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader - **DECLARES_METHOD** -> gui.sounds.ambients.IAppLoader.attachCursor (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader - **DECLARES_METHOD** -> gui.sounds.ambients.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader - **DECLARES_METHOD** -> gui.sounds.ambients.IAppLoader.fini (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader - **DECLARES_METHOD** -> gui.sounds.ambients.IAppLoader.createLobby (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader - **DECLARES_METHOD** -> gui.sounds.ambients.IAppLoader.detachCursor (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader - **DECLARES_METHOD** -> gui.sounds.ambients.IAppLoader.showLobby (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader - **DECLARES_METHOD** -> gui.sounds.ambients.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader - **DECLARES_METHOD** -> gui.sounds.ambients.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader - **DECLARES_METHOD** -> gui.sounds.ambients.IAppLoader.syncCursor (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader - **DECLARES_METHOD** -> gui.sounds.ambients.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader - **DECLARES_METHOD** -> gui.sounds.ambients.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader - **DECLARES_METHOD** -> gui.sounds.ambients.IAppLoader.init (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader - **DECLARES_METHOD** -> gui.sounds.ambients.IAppLoader.getApp (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader - **DECLARES_METHOD** -> gui.sounds.ambients.IAppLoader.handleKey (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader - **DECLARES_METHOD** -> gui.sounds.ambients.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.sounds.ambients - **IMPORTS** -> gui.sounds.filters (Runtime module namespace reference)
- gui.sounds.ambients.BattleSpaceEnv - **INHERITS** -> gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.BattleSpaceEnv - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaPeriodController (Runtime class __bases__)
- gui.sounds.ambients.BattleSpaceEnv - **DECLARES_METHOD** -> gui.sounds.ambients.BattleSpaceEnv.invalidatePeriodInfo (Runtime class dictionary)
- gui.sounds.ambients.BattleSpaceEnv - **DECLARES_METHOD** -> gui.sounds.ambients.BattleSpaceEnv.stop (Runtime class dictionary)
- gui.sounds.ambients.BattleSpaceEnv - **DECLARES_METHOD** -> gui.sounds.ambients.BattleSpaceEnv._updateBattleAmbient (Runtime class dictionary)
- gui.sounds.ambients.BattleSpaceEnv - **DECLARES_METHOD** -> gui.sounds.ambients.BattleSpaceEnv.setPeriodInfo (Runtime class dictionary)
- gui.sounds.ambients.BattleSpaceEnv - **DECLARES_METHOD** -> gui.sounds.ambients.BattleSpaceEnv.start (Runtime class dictionary)
- gui.sounds.ambients.BattleSpaceEnv - **DECLARES_METHOD** -> gui.sounds.ambients.BattleSpaceEnv._setAfterBattleAmbient (Runtime class dictionary)
- gui.sounds.ambients.BattleSpaceEnv - **DECLARES_METHOD** -> gui.sounds.ambients.BattleSpaceEnv._setBattleAmbient (Runtime class dictionary)
- gui.sounds.ambients.MissionsPremiumSoundEnv - **INHERITS** -> gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.EmptySound - **INHERITS** -> gui.sounds.ambients.SoundEvent (Runtime class __bases__)
- gui.sounds.ambients.EmptySound - **DECLARES_METHOD** -> gui.sounds.ambients.EmptySound.start (Runtime class dictionary)
- gui.sounds.ambients.EmptySound - **DECLARES_METHOD** -> gui.sounds.ambients.EmptySound.setParam (Runtime class dictionary)
- gui.sounds.ambients.EmptySound - **DECLARES_METHOD** -> gui.sounds.ambients.EmptySound.isPlaying (Runtime class dictionary)
- gui.sounds.ambients.EmptySound - **DECLARES_METHOD** -> gui.sounds.ambients.EmptySound.stop (Runtime class dictionary)
- gui.sounds.ambients.WindowViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.meta.WrapperViewMeta.WrapperViewMeta (Runtime class __bases__)
- gui.sounds.ambients.WindowViewMeta - **DECLARES_METHOD** -> gui.sounds.ambients.WindowViewMeta.as_getGeometryS (Runtime class dictionary)
- gui.sounds.ambients.WindowViewMeta - **DECLARES_METHOD** -> gui.sounds.ambients.WindowViewMeta.onWindowMinimize (Runtime class dictionary)
- gui.sounds.ambients.WindowViewMeta - **DECLARES_METHOD** -> gui.sounds.ambients.WindowViewMeta.onSourceLoaded (Runtime class dictionary)
- gui.sounds.ambients.WindowViewMeta - **DECLARES_METHOD** -> gui.sounds.ambients.WindowViewMeta.onTryClosing (Runtime class dictionary)
- gui.sounds.ambients.WindowViewMeta - **DECLARES_METHOD** -> gui.sounds.ambients.WindowViewMeta.as_setGeometryS (Runtime class dictionary)
- gui.sounds.ambients.SoundFilters - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.sounds.ambients.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.sounds.ambients.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.sounds.ambients.Notifiable - **DECLARES_METHOD** -> gui.sounds.ambients.Notifiable.startNotification (Runtime class dictionary)
- gui.sounds.ambients.Notifiable - **DECLARES_METHOD** -> gui.sounds.ambients.Notifiable.addNotificators (Runtime class dictionary)
- gui.sounds.ambients.Notifiable - **DECLARES_METHOD** -> gui.sounds.ambients.Notifiable.clearNotification (Runtime class dictionary)
- gui.sounds.ambients.Notifiable - **DECLARES_METHOD** -> gui.sounds.ambients.Notifiable.stopNotification (Runtime class dictionary)
- gui.sounds.ambients.Notifiable - **DECLARES_METHOD** -> gui.sounds.ambients.Notifiable.addNotificator (Runtime class dictionary)
- gui.sounds.ambients.BattleQueueEnv - **INHERITS** -> gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.sounds.ambients.SoundEnv - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.sounds.ambients.SoundEnv - **DECLARES_METHOD** -> gui.sounds.ambients.SoundEnv._setMusicParam (Runtime class dictionary)
- gui.sounds.ambients.SoundEnv - **DECLARES_METHOD** -> gui.sounds.ambients.SoundEnv.getFilters (Runtime class dictionary)
- gui.sounds.ambients.SoundEnv - **DECLARES_METHOD** -> gui.sounds.ambients.SoundEnv.getMusicEvent (Runtime class dictionary)
- gui.sounds.ambients.SoundEnv - **DECLARES_METHOD** -> gui.sounds.ambients.SoundEnv.getAmbientEvent (Runtime class dictionary)
- gui.sounds.ambients.SoundEnv - **DECLARES_METHOD** -> gui.sounds.ambients.SoundEnv.stop (Runtime class dictionary)
- gui.sounds.ambients.SoundEnv - **DECLARES_METHOD** -> gui.sounds.ambients.SoundEnv._setAmbientParam (Runtime class dictionary)
- gui.sounds.ambients.SoundEnv - **DECLARES_METHOD** -> gui.sounds.ambients.SoundEnv.start (Runtime class dictionary)
- gui.sounds.ambients.SoundEnv - **DECLARES_METHOD** -> gui.sounds.ambients.SoundEnv._onChanged (Runtime class dictionary)
- gui.sounds.ambients - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.sounds.ambients - **IMPORTS** -> MusicControllerWWISE (Runtime module namespace reference)
- gui.sounds.ambients - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.sounds.ambients.GuiAmbientsCtrl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.sounds.ambients.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__registerGFSoundEnv (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.ambients.GuiAmbientsCtrl._restartSounds (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl - **DECLARES_PROPERTY** -> gui.sounds.ambients.GuiAmbientsCtrl.app (Runtime property descriptor)
- gui.sounds.ambients.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.ambients.GuiAmbientsCtrl.stop (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.ambients.GuiAmbientsCtrl.setEnvForSpace (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__removeScaleformSoundEnv (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.ambients.GuiAmbientsCtrl.fini (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onSpaceChanged (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.ambients.GuiAmbientsCtrl._clearSoundEnv (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onAmbientChanged (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onGUISpaceEntered (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onViewDisposed (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onEnvChangeRequested (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.ambients.GuiAmbientsCtrl._buildSoundEnv (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__registerScaleformSoundEnv (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onGUISpaceLeft (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__removeGFSoundEnv (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.ambients.GuiAmbientsCtrl.init (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.ambients.GuiAmbientsCtrl.stopAllSounds (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onWindowStatusChanged (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.ambients.GuiAmbientsCtrl.start (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl - **DECLARES_METHOD** -> gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onViewLoaded (Runtime class dictionary)
- gui.sounds.ambients.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.sounds.ambients.IGuiLoader - **DECLARES_PROPERTY** -> gui.sounds.ambients.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.sounds.ambients.IGuiLoader - **DECLARES_PROPERTY** -> gui.sounds.ambients.IGuiLoader.scale (Runtime property descriptor)
- gui.sounds.ambients.IGuiLoader - **DECLARES_PROPERTY** -> gui.sounds.ambients.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.sounds.ambients.IGuiLoader - **DECLARES_PROPERTY** -> gui.sounds.ambients.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.sounds.ambients.IGuiLoader - **DECLARES_PROPERTY** -> gui.sounds.ambients.IGuiLoader.formatters (Runtime property descriptor)
- gui.sounds.ambients.IGuiLoader - **DECLARES_METHOD** -> gui.sounds.ambients.IGuiLoader.fini (Runtime class dictionary)
- gui.sounds.ambients.IGuiLoader - **DECLARES_METHOD** -> gui.sounds.ambients.IGuiLoader.init (Runtime class dictionary)
- gui.sounds.ambients.IGuiLoader - **DECLARES_PROPERTY** -> gui.sounds.ambients.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.sounds.ambients.IGuiLoader - **DECLARES_PROPERTY** -> gui.sounds.ambients.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.sounds.ambients.IGuiLoader - **DECLARES_PROPERTY** -> gui.sounds.ambients.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.sounds.ambients.IGuiLoader - **DECLARES_PROPERTY** -> gui.sounds.ambients.IGuiLoader.tutorial (Runtime property descriptor)
- gui.sounds.ambients.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.sounds.ambients.Event - **DECLARES_METHOD** -> gui.sounds.ambients.Event.clear (Runtime class dictionary)
- gui.sounds.ambients.PeriodicNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.sounds.ambients.PeriodicNotifier - **DECLARES_METHOD** -> gui.sounds.ambients.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)