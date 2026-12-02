# BattleReplay

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/BattleReplay
- **Objects:** 334
- **Updated:** 2026-12-02 10:56:44

## Objects

### BattleReplay

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/BattleReplay.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 82, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_PERIOD", 
    "AUTO_RECORD_TEMP_FILENAME", 
    "AreaDestructibles", 
    "ArenaType", 
    "AvatarInfo", 
    "BWReplay", 
    "BattleReplay", 
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "CallbackDataNames", 
    "CommandMapping", 
    "EffectsList", 
    "Event", 
    "FAST_FORWARD_STEP", 
    "FIXED_REPLAY_FILENAME", 
    "GUI_CTRL_MODE_FLAG", 
    "IAppLoader", 
    "IBattleSessionProvider", 
    "IConnectionManager", 
    "IGameplayLogic", 
    "ILobbyContext", 
    "ISettingsCore", 
    "Keys", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "MIN_REPLAY_TIME", 
    "Math", 
    "NULL_ENTITY_ID", 
    "REPLAY_FILE_EXTENSION", 
    "REPLAY_TIME_MARK_CLIENT_READY", 
    "REPLAY_TIME_MARK_CURRENT_TIME", 
    "REPLAY_TIME_MARK_REPLAY_FINISHED", 
    "ReplayEventID", 
    "Settings", 
    "SimulatedAoI", 
    "SoftException", 
    "TriggersManager", 
    "_FORWARD_INPUT_CTRL_MODES", 
    "_IGNORED_SWITCHING_CTRL_MODES", 
    "_JSON_Encode", 
    "_logger", 
    "absolute_import", 
    "base64compat", 
    "collectReplayModeTag", 
    "constants", 
    "copy", 
    "datetime", 
    "defaultdict", 
    "dependency", 
    "g_playerEvents", 
    "g_replayCtrl", 
    "g_replayEvents", 
    "getFullClientVersion", 
    "getSpaceID", 
    "getUsedInReplaysConfigKeys", 
    "isFinished", 
    "isLoading", 
    "isPlayerAccount", 
    "isPlayerAvatar", 
    "isPlaying", 
    "isRecording", 
    "isServerSideReplay", 
    "json", 
    "logging", 
    "lrange", 
    "open", 
    "os", 
    "pickle", 
    "print_function", 
    "settings", 
    "viewitems", 
    "viewvalues", 
    "zlib"
  ]
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.ARENA_PERIOD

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

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.AUTO_RECORD_TEMP_FILENAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

temp

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.AvatarInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "BigWorld.Entity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 149, 
  "attribute_names": [
    "_BattleReplay__cleanupAfterTimeWarp", 
    "_BattleReplay__enableInGameEffects", 
    "_BattleReplay__getArenaVehiclesInfo", 
    "_BattleReplay__getBranchAndRevision", 
    "_BattleReplay__goToNextReplay", 
    "_BattleReplay__gotoBoundMode", 
    "_BattleReplay__gotoUnboundMode", 
    "_BattleReplay__isAllowedSavedCamera", 
    "_BattleReplay__isKillCamActive", 
    "_BattleReplay__logSVNInfo", 
    "_BattleReplay__onAccountBecomePlayer", 
    "_BattleReplay__onAmmoButtonPressed", 
    "_BattleReplay__onArenaPeriodChange", 
    "_BattleReplay__onAvatarBecomePlayer", 
    "_BattleReplay__onAvatarObserverVehicleChanged", 
    "_BattleReplay__onBattleResultsReceived", 
    "_BattleReplay__onCameraChanged", 
    "_BattleReplay__onObserverVehicleChanged", 
    "_BattleReplay__onSettingsChanging", 
    "_BattleReplay__onTimeWarpFinished", 
    "_BattleReplay__onVehicleEnterWorld", 
    "_BattleReplay__previousMode", 
    "_BattleReplay__showInfoMessage", 
    "_BattleReplay__showInfoMessages", 
    "_BattleReplay__startAutoRecord", 
    "_BattleReplay__timeWarp", 
    "acceptVersionDiffering", 
    "appLoader", 
    "arenaInfo", 
    "autoStartBattleReplay", 
    "bindToVehicleForServerSideReplay", 
    "compressed", 
    "connectionMgr", 
    "currentTime", 
    "delDataCallback", 
    "destroy", 
    "disableTimeWarp", 
    "enableAutoRecordingBattles", 
    "enableTimeWarp", 
    "fps", 
    "gameplay", 
    "getAimClipPosition", 
    "getArcadeGunMarkerSize", 
    "getArenaLength", 
    "getArenaPeriod", 
    "getAutoStartFileName", 
    "getControlMode", 
    "getDualAccMarkerSize", 
    "getEquipmentId", 
    "getGunMarkerParams", 
    "getGunMarkerPos", 
    "getGunPitch", 
    "getGunRotatorTargetPoint", 
    "getPlaybackSpeedIdx", 
    "getRecordedControlMode", 
    "getSPGGunMarkerParams", 
    "getSetting", 
    "getSpaceID", 
    "getTurretYaw", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isAllyToObservedVehicle", 
    "isAutoRecordingEnabled", 
    "isClientReady", 
    "isControllingCamera", 
    "isFinished", 
    "isFinishedNoPlayCheck", 
    "isLaggingNow", 
    "isLoading", 
    "isNeedToPlay", 
    "isNormalSpeed", 
    "isOffline", 
    "isPaused", 
    "isPlaying", 
    "isRecording", 
    "isServerAim", 
    "isServerSideReplay", 
    "isTimeWarpInProgress", 
    "isUpdateGunOnTimeWarp", 
    "isVehicleChanging", 
    "loadServerSettings", 
    "lobbyContext", 
    "onBattleChatMessage", 
    "onBattleLoadingFinished", 
    "onClientReady", 
    "onClientVersionDiffers", 
    "onControlModeChanged", 
    "onEntityAoIChangedCallback", 
    "onLockTarget", 
    "onPlayerVehicleIDChanged", 
    "onPostTickCallback", 
    "onReplayFinished", 
    "onReplayMetaData", 
    "onReplayTerminated", 
    "onRespawnMode", 
    "onSetEquipmentId", 
    "onSniperModeChanged", 
    "ping", 
    "play", 
    "playbackSpeed", 
    "playerVehicleID", 
    "predefinedVehicleID", 
    "printAIMType", 
    "record", 
    "registerWotReplayFileExtension", 
    "resetArenaPeriod", 
    "resetPlaybackSpeedIdx", 
    "resetUpdateGunOnTimeWarp", 
    "rewind", 
    "scriptModalWindowsEnabled", 
    "serializeCallbackData", 
    "sessionProvider", 
    "setAimClipPosition", 
    "setAmmoSetting", 
    "setArcadeGunMarkerSize", 
    "setArenaPeriod", 
    "setArenaStatisticsStr", 
    "setConsumablesPosition", 
    "setControlMode", 
    "setDataCallback", 
    "setDualAccMarkerSize", 
    "setEquipmentID", 
    "setFpsPingLag", 
    "setGunMarkerParams", 
    "setGunPitch", 
    "setGunReloadTime", 
    "setGunRotatorTargetPoint", 
    "setPlaybackSpeedIdx", 
    "setPlayerVehicleID", 
    "setResultingFileName", 
    "setSPGGunMarkerParams", 
    "setServerSetting", 
    "setSetting", 
    "setTurretYaw", 
    "setUseServerAim", 
    "settingsCore", 
    "stop", 
    "stopCameraControl", 
    "subscribe", 
    "timeWarp", 
    "unsubscribe", 
    "updateArenaInfo", 
    "useSyncroniusResourceLoading", 
    "warpTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay._BattleReplay__cleanupAfterTimeWarp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay._BattleReplay__enableInGameEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay._BattleReplay__getArenaVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Vehicles

### BattleReplay.BattleReplay._BattleReplay__getBranchAndRevision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay._BattleReplay__goToNextReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay._BattleReplay__gotoBoundMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay._BattleReplay__gotoUnboundMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay._BattleReplay__isAllowedSavedCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay._BattleReplay__isKillCamActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay._BattleReplay__logSVNInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay._BattleReplay__onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay._BattleReplay__onAmmoButtonPressed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay._BattleReplay__onArenaPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, periodEndTime, periodLength, periodAdditionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay._BattleReplay__onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay._BattleReplay__onAvatarObserverVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### BattleReplay.BattleReplay._BattleReplay__onBattleResultsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, results)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay._BattleReplay__onCameraChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay._BattleReplay__onObserverVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Replays and Battle Recording

### BattleReplay.BattleReplay._BattleReplay__onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Resources and Configuration, XML and Game Configuration

### BattleReplay.BattleReplay._BattleReplay__onTimeWarpFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay._BattleReplay__onVehicleEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Vehicles

### BattleReplay.BattleReplay._BattleReplay__showInfoMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay._BattleReplay__showInfoMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay._BattleReplay__startAutoRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay._BattleReplay__timeWarp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.acceptVersionDiffering

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.arenaInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.autoStartBattleReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.bindToVehicleForServerSideReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Replays and Battle Recording, Vehicles

### BattleReplay.BattleReplay.compressed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.currentTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.delDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Replays and Battle Recording

### BattleReplay.BattleReplay.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.disableTimeWarp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.enableAutoRecordingBattles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Replays and Battle Recording, Equipment and Consumables

### BattleReplay.BattleReplay.enableTimeWarp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.fps

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.getAimClipPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.getArcadeGunMarkerSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Replays and Battle Recording

### BattleReplay.BattleReplay.getArenaLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.getArenaPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.getAutoStartFileName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.getControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.getDualAccMarkerSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Replays and Battle Recording

### BattleReplay.BattleReplay.getEquipmentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.getGunMarkerParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, defaultPos, defaultDir)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Replays and Battle Recording

### BattleReplay.BattleReplay.getGunMarkerPos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Replays and Battle Recording

### BattleReplay.BattleReplay.getGunPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.getGunRotatorTargetPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Turrets and Guns

### BattleReplay.BattleReplay.getPlaybackSpeedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Replays and Battle Recording, Equipment and Consumables, Vehicle Physics and Movement

### BattleReplay.BattleReplay.getRecordedControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.getSPGGunMarkerParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Replays and Battle Recording

### BattleReplay.BattleReplay.getSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.getTurretYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Turrets and Guns

### BattleReplay.BattleReplay.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown, key, mods, isRepeat, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Replays and Battle Recording

### BattleReplay.BattleReplay.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Replays and Battle Recording

### BattleReplay.BattleReplay.isAllyToObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Vehicles

### BattleReplay.BattleReplay.isAutoRecordingEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Replays and Battle Recording, Equipment and Consumables

### BattleReplay.BattleReplay.isClientReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.isControllingCamera

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.isFinishedNoPlayCheck

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.isLaggingNow

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.isLoading

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.isNeedToPlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity_id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.isNormalSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Vehicle Physics and Movement

### BattleReplay.BattleReplay.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.isPaused

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.isPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.isRecording

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Replays and Battle Recording, Equipment and Consumables

### BattleReplay.BattleReplay.isServerAim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.isServerSideReplay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.isTimeWarpInProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.isUpdateGunOnTimeWarp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.isVehicleChanging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Vehicles

### BattleReplay.BattleReplay.loadServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Replays and Battle Recording, Resources and Configuration

### BattleReplay.BattleReplay.onBattleChatMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageText, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Social Features and Communication

### BattleReplay.BattleReplay.onBattleLoadingFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.onClientReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.onClientVersionDiffers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.onControlModeChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.onEntityAoIChangedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, witnessID, entityID, hasEnteredAoI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### BattleReplay.BattleReplay.onLockTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lock, playVoiceNotifications)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.onPlayerVehicleIDChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.onPostTickCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Replays and Battle Recording

### BattleReplay.BattleReplay.onReplayFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.onReplayMetaData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, metaData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.onReplayTerminated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.onRespawnMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.onSetEquipmentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.onSniperModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.ping

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.play

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.playbackSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Replays and Battle Recording, Equipment and Consumables, Vehicle Physics and Movement

### BattleReplay.BattleReplay.playerVehicleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.printAIMType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.record

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.registerWotReplayFileExtension

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.resetArenaPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.resetPlaybackSpeedIdx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Replays and Battle Recording, Equipment and Consumables, Vehicle Physics and Movement

### BattleReplay.BattleReplay.resetUpdateGunOnTimeWarp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.rewind

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.scriptModalWindowsEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Replays and Battle Recording

### BattleReplay.BattleReplay.serializeCallbackData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cbkName, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Replays and Battle Recording

### BattleReplay.BattleReplay.setAimClipPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.setAmmoSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.setArcadeGunMarkerSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Replays and Battle Recording

### BattleReplay.BattleReplay.setArenaPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, length)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.setArenaStatisticsStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.setConsumablesPosition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.setControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.setDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Replays and Battle Recording

### BattleReplay.BattleReplay.setDualAccMarkerSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Replays and Battle Recording

### BattleReplay.BattleReplay.setEquipmentID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.setFpsPingLag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fps, ping, isLaggingNow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.setGunMarkerParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMarkerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Replays and Battle Recording

### BattleReplay.BattleReplay.setGunPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.setGunReloadTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Turrets and Guns

### BattleReplay.BattleReplay.setGunRotatorTargetPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Turrets and Guns

### BattleReplay.BattleReplay.setPlaybackSpeedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Replays and Battle Recording, Equipment and Consumables, Vehicle Physics and Movement

### BattleReplay.BattleReplay.setPlayerVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.setResultingFileName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.setSPGGunMarkerParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dispersionAngle, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Replays and Battle Recording

### BattleReplay.BattleReplay.setServerSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.setSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.setTurretYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Turrets and Guns

### BattleReplay.BattleReplay.setUseServerAim

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, server_aim)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.stopCameraControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Replays and Battle Recording

### BattleReplay.BattleReplay.timeWarp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Replays and Battle Recording

### BattleReplay.BattleReplay.updateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.BattleReplay.useSyncroniusResourceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, use)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Replays and Battle Recording, Resources and Configuration

### BattleReplay.BattleReplay.warpTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.CTRL_MODE_NAME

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.CallbackDataNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APPLY_ZOOM", 
    "BW_CHAT2_REPLAY_ACTION_RECEIVED_CALLBACK", 
    "CLIENT_VEHICLE_STATE_GROUP", 
    "DYN_SQUAD_ACCEPT_ACTION_NAME", 
    "DYN_SQUAD_REJECT_ACTION_NAME", 
    "DYN_SQUAD_SEND_ACTION_NAME", 
    "GUN_DAMAGE_SOUND", 
    "HIDE_AUTO_AIM_MARKER", 
    "HIDE_BATTLE_HINT", 
    "HINT_CLOSE", 
    "HINT_COMPLETE", 
    "HINT_HIDE", 
    "HINT_ONHIDED", 
    "HINT_SHOW", 
    "MT_CONFIG_CALLBACK", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "SHOW_AUTO_AIM_MARKER", 
    "SHOW_BATTLE_HINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Replays and Battle Recording

### BattleReplay.FAST_FORWARD_STEP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

20.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.FIXED_REPLAY_FILENAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

replay_last_battle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.GUI_CTRL_MODE_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "AIMING_ENABLED", 
    "CURSOR_ATTACHED", 
    "CURSOR_DETACHED", 
    "CURSOR_VISIBLE", 
    "GUI_ENABLED", 
    "MOVING_DISABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IAppLoader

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### BattleReplay.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IBattleSessionProvider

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

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Social Features and Communication

### BattleReplay.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Replays and Battle Recording, Social Features and Communication

### BattleReplay.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Security and Validation, Vehicles

### BattleReplay.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Replays and Battle Recording

### BattleReplay.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Vehicles

### BattleReplay.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Replays and Battle Recording, Vehicles

### BattleReplay.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Vehicles

### BattleReplay.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Vehicles

### BattleReplay.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Vehicles

### BattleReplay.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Vehicles

### BattleReplay.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Replays and Battle Recording, Vehicles

### BattleReplay.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Replays and Battle Recording, Vehicles

### BattleReplay.IConnectionManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Replays and Battle Recording

### BattleReplay.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Replays and Battle Recording

### BattleReplay.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Replays and Battle Recording

### BattleReplay.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols, Replays and Battle Recording

### BattleReplay.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Replays and Battle Recording

### BattleReplay.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Replays and Battle Recording

### BattleReplay.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Replays and Battle Recording

### BattleReplay.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Replays and Battle Recording

### BattleReplay.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Replays and Battle Recording

### BattleReplay.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Replays and Battle Recording

### BattleReplay.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Replays and Battle Recording

### BattleReplay.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Replays and Battle Recording

### BattleReplay.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Replays and Battle Recording

### BattleReplay.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Replays and Battle Recording

### BattleReplay.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Replays and Battle Recording

### BattleReplay.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Replays and Battle Recording

### BattleReplay.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols, Replays and Battle Recording

### BattleReplay.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols, Graphics and Rendering

### BattleReplay.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols, Replays and Battle Recording

### BattleReplay.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Replays and Battle Recording

### BattleReplay.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Replays and Battle Recording

### BattleReplay.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Replays and Battle Recording

### BattleReplay.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Replays and Battle Recording

### BattleReplay.IGameplayLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IGameplayLogic.addOneshotObserver

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Replays and Battle Recording

### BattleReplay.IGameplayLogic.addStateEnterBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IGameplayLogic.addStateExitBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IGameplayLogic.addStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Replays and Battle Recording

### BattleReplay.IGameplayLogic.goToLoginByDisconnectRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IGameplayLogic.goToLoginByError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IGameplayLogic.goToLoginByEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Replays and Battle Recording

### BattleReplay.IGameplayLogic.goToLoginByKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IGameplayLogic.goToLoginByRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IGameplayLogic.postStateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Replays and Battle Recording

### BattleReplay.IGameplayLogic.quitFromGame

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IGameplayLogic.removeStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Replays and Battle Recording

### BattleReplay.IGameplayLogic.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IGameplayLogic.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.IGameplayLogic.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Timers and Scheduling

### BattleReplay.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Replays and Battle Recording

### BattleReplay.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Resources and Configuration, XML and Game Configuration

### BattleReplay.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Resources and Configuration, XML and Game Configuration

### BattleReplay.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Resources and Configuration, XML and Game Configuration

### BattleReplay.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Resources and Configuration, XML and Game Configuration

### BattleReplay.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Resources and Configuration, XML and Game Configuration

### BattleReplay.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Resources and Configuration, XML and Game Configuration

### BattleReplay.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Resources and Configuration, XML and Game Configuration

### BattleReplay.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Resources and Configuration, XML and Game Configuration

### BattleReplay.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Resources and Configuration, XML and Game Configuration

### BattleReplay.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Resources and Configuration, XML and Game Configuration

### BattleReplay.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Resources and Configuration, XML and Game Configuration

### BattleReplay.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Resources and Configuration, XML and Game Configuration

### BattleReplay.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Resources and Configuration, XML and Game Configuration

### BattleReplay.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Resources and Configuration, XML and Game Configuration

### BattleReplay.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Resources and Configuration, XML and Game Configuration

### BattleReplay.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Resources and Configuration, XML and Game Configuration

### BattleReplay.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording, Resources and Configuration

### BattleReplay.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Resources and Configuration, XML and Game Configuration

### BattleReplay.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Replays and Battle Recording, Resources and Configuration

### BattleReplay.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Resources and Configuration, XML and Game Configuration

### BattleReplay.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Resources and Configuration, XML and Game Configuration

### BattleReplay.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Resources and Configuration, XML and Game Configuration

### BattleReplay.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Replays and Battle Recording

### BattleReplay.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Replays and Battle Recording

### BattleReplay.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Replays and Battle Recording

### BattleReplay.MIN_REPLAY_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.NULL_ENTITY_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.REPLAY_FILE_EXTENSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

.wotreplay

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.ReplayEventID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "REPLAY_FINISHED", 
    "REPLAY_NEXT", 
    "REPLAY_REWIND", 
    "REPLAY_VERSION_CONFIRMATION", 
    "REPLAY_VERSION_CONFIRMED", 
    "SERVER_REPLAY_ENTERING", 
    "SERVER_REPLAY_EXITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Replays and Battle Recording

### BattleReplay.SimulatedAoI

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "changeVehicle", 
    "flush", 
    "handleAoIEvent", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.SimulatedAoI.changeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.SimulatedAoI"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Vehicles

### BattleReplay.SimulatedAoI.flush

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.SimulatedAoI"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.SimulatedAoI.handleAoIEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, witnessID, entityID, hasEnteredAoI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.SimulatedAoI"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Replays and Battle Recording

### BattleReplay.SimulatedAoI.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.SimulatedAoI"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.SoftException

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Replays and Battle Recording

### BattleReplay._JSON_Encode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Replays and Battle Recording

### BattleReplay.collectReplayModeTag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.defaultdict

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleReplay.defaultdict"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Replays and Battle Recording

### BattleReplay.g_replayCtrl

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    {
      "name": "_BattleReplay__replayCtrl", 
      "type": "BigWorld.WGReplayController"
    }, 
    {
      "name": "_BattleReplay__cameraMatrixBeforeRewind", 
      "type": "Math.Matrix"
    }, 
    {
      "name": "_BattleReplay__playbackSpeedModifiersStr", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_BattleReplay__updateGunOnTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__warpTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "onCommandReceived", 
      "type": "Event.Event"
    }, 
    {
      "name": "_BattleReplay__playerDatabaseID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__wasKillCamActived", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__playbackSpeedModifiers", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_BattleReplay__fileName", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_BattleReplay__playList", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_BattleReplay__lastObservedVehicleID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__isAutoRecordingEnabled", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__equipmentId", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_BattleReplay__isFinished", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onAmmoSettingChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "onStopped", 
      "type": "Event.Event"
    }, 
    {
      "name": "_BattleReplay__previousPeriod", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "replayTimeout", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__playbackSpeedIdx", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__aoi", 
      "type": "BattleReplay.SimulatedAoI"
    }, 
    {
      "name": "_BattleReplay__isChatPlaybackEnabled", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__quitAfterStop", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__gunWasLockedBeforePause", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__enableTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__isFinishAfterKillCamEnds", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onServerAimChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_BattleReplay__arenaPeriod", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__arenaStartTime", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_BattleReplay__savedPlaybackSpeedIdx", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__replayDir", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_BattleReplay__serverSettings", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_BattleReplay__rewind", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__isMenuShowed", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__isPlayingPlayList", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__ctrlModeBeforeRewind", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_BattleReplay__originalPickleLoads", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_BattleReplay__settings", 
      "type": "ResMgr.DataSection"
    }, 
    {
      "name": "_BattleReplay__isVehicleChanging", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.g_replayEvents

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

### BattleReplay.getFullClientVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.getSpaceID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.getUsedInReplaysConfigKeys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Resources and Configuration

### BattleReplay.isFinished

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.isLoading

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.isPlayerAccount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.isPlayerAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.isPlaying

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### BattleReplay.isRecording

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Replays and Battle Recording, Equipment and Consumables

### BattleReplay.isServerSideReplay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Replays and Battle Recording

### BattleReplay.lrange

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

**Additional Topics:** Equipment and Consumables, Progression and Economy, Replays and Battle Recording

### BattleReplay.open

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Open file and return a stream.  Raise IOError upon failure.

file is either a text or byte string giving the name (and the path
if the file isn't in the current working directory) of the file to
be opened or an integer file descriptor of the file to be
wrapped. (If a file descriptor is given, it is closed when the
returned I/O object is closed, unless closefd is set to False.)

mode is an optional string that specifies the mode in which the file
is opened. It defaults to 'r' which means open for reading in text
mode.  Other common values are 'w' for writing (truncating the file if
it already exists), and 'a' for appending (which on some Unix systems,
means that all writes append to the end of the file regardless of the
current seek position). In text mode, if encoding is not specified the
encoding used is platform dependent. (For reading and writing raw
bytes use binary mode and leave encoding unspecified.) The available
modes are:

========= ===============================================================
Character Meaning
--------- ---------------------------------------------------------------
'r'       open for reading (default)
'w'       open for writing, truncating the file first
'a'       open for writing, appending to the end of the file if it exists
'b'       binary mode
't'       text mode (default)
'+'       open a disk file for updating (reading and writing)
'U'       universal newline mode (for backwards compatibility; unneeded
          for new code)
========= ===============================================================

The default mode is 'rt' (open for reading text). For binary random
access, the mode 'w+b' opens and truncates the file to 0 bytes, while
'r+b' opens the file without truncation.

Python distinguishes between files opened in binary and text modes,
even when the underlying operating system doesn't. Files opened in
binary mode (appending 'b' to the mode argument) return contents as
bytes objects without any decoding. In text mode (the

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, Platform and System Integration, Battle Modes and Scenarios, Equipment and Consumables

### BattleReplay.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### BattleReplay.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

## Relationships

- BattleReplay - **IMPORTS** -> zlib (Runtime module namespace reference)
- BattleReplay - **EXPOSES_RUNTIME_INSTANCE** -> BattleReplay.BattleReplay (Instance found in module global namespace)
- BattleReplay - **IMPORTS** -> AreaDestructibles (Runtime module namespace reference)
- BattleReplay.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BattleReplay - **IMPORTS** -> datetime (Runtime module namespace reference)
- BattleReplay - **IMPORTS** -> constants (Runtime module namespace reference)
- BattleReplay.CallbackDataNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BattleReplay - **IMPORTS** -> Math (Runtime module namespace reference)
- BattleReplay.GUI_CTRL_MODE_FLAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BattleReplay - **IMPORTS** -> py2to3.compat.base64compat (Runtime module namespace reference)
- BattleReplay - **IMPORTS** -> Keys (Runtime module namespace reference)
- BattleReplay.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BattleReplay.IConnectionManager - **DECLARES_METHOD** -> BattleReplay.IConnectionManager.initiateConnection (Runtime class dictionary)
- BattleReplay.IConnectionManager - **DECLARES_METHOD** -> BattleReplay.IConnectionManager.isConnected (Runtime class dictionary)
- BattleReplay.IConnectionManager - **DECLARES_PROPERTY** -> BattleReplay.IConnectionManager.serverUserName (Runtime property descriptor)
- BattleReplay.IConnectionManager - **DECLARES_METHOD** -> BattleReplay.IConnectionManager.setLastLogin (Runtime class dictionary)
- BattleReplay.IConnectionManager - **DECLARES_PROPERTY** -> BattleReplay.IConnectionManager.connectionMethod (Runtime property descriptor)
- BattleReplay.IConnectionManager - **DECLARES_METHOD** -> BattleReplay.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- BattleReplay.IConnectionManager - **DECLARES_PROPERTY** -> BattleReplay.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- BattleReplay.IConnectionManager - **DECLARES_PROPERTY** -> BattleReplay.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- BattleReplay.IConnectionManager - **DECLARES_METHOD** -> BattleReplay.IConnectionManager.isDisconnected (Runtime class dictionary)
- BattleReplay.IConnectionManager - **DECLARES_PROPERTY** -> BattleReplay.IConnectionManager.areaID (Runtime property descriptor)
- BattleReplay.IConnectionManager - **DECLARES_PROPERTY** -> BattleReplay.IConnectionManager.loginName (Runtime property descriptor)
- BattleReplay.IConnectionManager - **DECLARES_METHOD** -> BattleReplay.IConnectionManager.disconnect (Runtime class dictionary)
- BattleReplay.IConnectionManager - **DECLARES_METHOD** -> BattleReplay.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- BattleReplay.IConnectionManager - **DECLARES_PROPERTY** -> BattleReplay.IConnectionManager.url (Runtime property descriptor)
- BattleReplay.IConnectionManager - **DECLARES_METHOD** -> BattleReplay.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- BattleReplay.IConnectionManager - **DECLARES_PROPERTY** -> BattleReplay.IConnectionManager.lastLoginName (Runtime property descriptor)
- BattleReplay.IConnectionManager - **DECLARES_PROPERTY** -> BattleReplay.IConnectionManager.availableHosts (Runtime property descriptor)
- BattleReplay.IConnectionManager - **DECLARES_METHOD** -> BattleReplay.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- BattleReplay.IConnectionManager - **DECLARES_PROPERTY** -> BattleReplay.IConnectionManager.databaseID (Runtime property descriptor)
- BattleReplay.IConnectionManager - **DECLARES_METHOD** -> BattleReplay.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- BattleReplay.IConnectionManager - **DECLARES_PROPERTY** -> BattleReplay.IConnectionManager.peripheryID (Runtime property descriptor)
- BattleReplay.IConnectionManager - **DECLARES_METHOD** -> BattleReplay.IConnectionManager.isStandalone (Runtime class dictionary)
- BattleReplay - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- BattleReplay - **IMPORTS** -> json (Runtime module namespace reference)
- BattleReplay.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BattleReplay.ISettingsCore - **DECLARES_METHOD** -> BattleReplay.ISettingsCore.clearStorages (Runtime class dictionary)
- BattleReplay.ISettingsCore - **DECLARES_PROPERTY** -> BattleReplay.ISettingsCore.isReady (Runtime property descriptor)
- BattleReplay.ISettingsCore - **DECLARES_METHOD** -> BattleReplay.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- BattleReplay.ISettingsCore - **DECLARES_METHOD** -> BattleReplay.ISettingsCore.revertSettings (Runtime class dictionary)
- BattleReplay.ISettingsCore - **DECLARES_METHOD** -> BattleReplay.ISettingsCore.applySetting (Runtime class dictionary)
- BattleReplay.ISettingsCore - **DECLARES_METHOD** -> BattleReplay.ISettingsCore.fini (Runtime class dictionary)
- BattleReplay.ISettingsCore - **DECLARES_METHOD** -> BattleReplay.ISettingsCore.applyStorages (Runtime class dictionary)
- BattleReplay.ISettingsCore - **DECLARES_PROPERTY** -> BattleReplay.ISettingsCore.interfaceScale (Runtime property descriptor)
- BattleReplay.ISettingsCore - **DECLARES_METHOD** -> BattleReplay.ISettingsCore.packSettings (Runtime class dictionary)
- BattleReplay.ISettingsCore - **DECLARES_METHOD** -> BattleReplay.ISettingsCore.isSettingChanged (Runtime class dictionary)
- BattleReplay.ISettingsCore - **DECLARES_METHOD** -> BattleReplay.ISettingsCore.clear (Runtime class dictionary)
- BattleReplay.ISettingsCore - **DECLARES_PROPERTY** -> BattleReplay.ISettingsCore.serverSettings (Runtime property descriptor)
- BattleReplay.ISettingsCore - **DECLARES_METHOD** -> BattleReplay.ISettingsCore.init (Runtime class dictionary)
- BattleReplay.ISettingsCore - **DECLARES_METHOD** -> BattleReplay.ISettingsCore.previewSetting (Runtime class dictionary)
- BattleReplay.ISettingsCore - **DECLARES_METHOD** -> BattleReplay.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- BattleReplay.ISettingsCore - **DECLARES_METHOD** -> BattleReplay.ISettingsCore.getSetting (Runtime class dictionary)
- BattleReplay.ISettingsCore - **DECLARES_METHOD** -> BattleReplay.ISettingsCore.getApplyMethod (Runtime class dictionary)
- BattleReplay.ISettingsCore - **DECLARES_PROPERTY** -> BattleReplay.ISettingsCore.storages (Runtime property descriptor)
- BattleReplay.ISettingsCore - **DECLARES_PROPERTY** -> BattleReplay.ISettingsCore.options (Runtime property descriptor)
- BattleReplay.ISettingsCore - **DECLARES_METHOD** -> BattleReplay.ISettingsCore.applySettings (Runtime class dictionary)
- BattleReplay.ISettingsCore - **DECLARES_METHOD** -> BattleReplay.ISettingsCore.confirmChanges (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **DECLARES_PROPERTY** -> BattleReplay.IBattleSessionProvider.dynamic (Runtime property descriptor)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **DECLARES_PROPERTY** -> BattleReplay.IBattleSessionProvider.battleCache (Runtime property descriptor)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **DECLARES_PROPERTY** -> BattleReplay.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.start (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.exit (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **DECLARES_PROPERTY** -> BattleReplay.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.stop (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **DECLARES_PROPERTY** -> BattleReplay.IBattleSessionProvider.shared (Runtime property descriptor)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **DECLARES_PROPERTY** -> BattleReplay.IBattleSessionProvider.invitations (Runtime property descriptor)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.getCtx (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider - **DECLARES_METHOD** -> BattleReplay.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- BattleReplay - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- BattleReplay - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- BattleReplay.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- BattleReplay.defaultdict - **DECLARES_METHOD** -> BattleReplay.defaultdict.copy (Runtime class dictionary)
- BattleReplay.ReplayEventID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BattleReplay - **IMPORTS** -> Settings (Runtime module namespace reference)
- BattleReplay.BattleReplay - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BattleReplay.BattleReplay - **DECLARES_PROPERTY** -> BattleReplay.BattleReplay.ping (Runtime property descriptor)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.autoStartBattleReplay (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.getTurretYaw (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_PROPERTY** -> BattleReplay.BattleReplay.isUpdateGunOnTimeWarp (Runtime property descriptor)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.useSyncroniusResourceLoading (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.registerWotReplayFileExtension (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.bindToVehicleForServerSideReplay (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.setArenaPeriod (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay._BattleReplay__gotoUnboundMode (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay._BattleReplay__onSettingsChanging (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.onPostTickCallback (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.setPlaybackSpeedIdx (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_PROPERTY** -> BattleReplay.BattleReplay.isLaggingNow (Runtime property descriptor)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.getGunMarkerPos (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.onClientReady (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay._BattleReplay__onBattleResultsReceived (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay._BattleReplay__isAllowedSavedCamera (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_PROPERTY** -> BattleReplay.BattleReplay.fps (Runtime property descriptor)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.serializeCallbackData (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_PROPERTY** -> BattleReplay.BattleReplay.isControllingCamera (Runtime property descriptor)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.stop (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.setResultingFileName (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.subscribe (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.stopCameraControl (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.getSPGGunMarkerParams (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.setFpsPingLag (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_PROPERTY** -> BattleReplay.BattleReplay.arenaInfo (Runtime property descriptor)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.setPlayerVehicleID (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.setControlMode (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.onRespawnMode (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.onClientVersionDiffers (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.setEquipmentID (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.setTurretYaw (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.setAimClipPosition (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_PROPERTY** -> BattleReplay.BattleReplay.isOffline (Runtime property descriptor)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.getEquipmentId (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay._BattleReplay__onAvatarObserverVehicleChanged (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.resetPlaybackSpeedIdx (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.getGunPitch (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.setArcadeGunMarkerSize (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.setSPGGunMarkerParams (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.onControlModeChanged (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.setGunReloadTime (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_PROPERTY** -> BattleReplay.BattleReplay.isServerAim (Runtime property descriptor)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay._BattleReplay__onObserverVehicleChanged (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.delDataCallback (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay._BattleReplay__startAutoRecord (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.resetUpdateGunOnTimeWarp (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.isFinished (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay._BattleReplay__onAvatarBecomePlayer (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_PROPERTY** -> BattleReplay.BattleReplay.isRecording (Runtime property descriptor)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.onBattleLoadingFinished (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay._BattleReplay__onVehicleEnterWorld (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay._BattleReplay__getBranchAndRevision (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.onReplayFinished (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_PROPERTY** -> BattleReplay.BattleReplay.isPlaying (Runtime property descriptor)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.getRecordedControlMode (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.getArcadeGunMarkerSize (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.setGunPitch (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay._BattleReplay__goToNextReplay (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay._BattleReplay__showInfoMessage (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.isFinishedNoPlayCheck (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_PROPERTY** -> BattleReplay.BattleReplay.compressed (Runtime property descriptor)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay._BattleReplay__isKillCamActive (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.acceptVersionDiffering (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.onLockTarget (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay._BattleReplay__onAccountBecomePlayer (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.setDualAccMarkerSize (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.getArenaLength (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_PROPERTY** -> BattleReplay.BattleReplay.playbackSpeed (Runtime property descriptor)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay._BattleReplay__onCameraChanged (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay._BattleReplay__cleanupAfterTimeWarp (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay._BattleReplay__onTimeWarpFinished (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.getDualAccMarkerSize (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_PROPERTY** -> BattleReplay.BattleReplay.scriptModalWindowsEnabled (Runtime property descriptor)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.setUseServerAim (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.getSetting (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.enableTimeWarp (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.getAimClipPosition (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.onBattleChatMessage (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_PROPERTY** -> BattleReplay.BattleReplay.warpTime (Runtime property descriptor)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.setGunMarkerParams (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.isAllyToObservedVehicle (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_PROPERTY** -> BattleReplay.BattleReplay.playerVehicleID (Runtime property descriptor)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.setDataCallback (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.updateArenaInfo (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.unsubscribe (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay._BattleReplay__showInfoMessages (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.onEntityAoIChangedCallback (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_PROPERTY** -> BattleReplay.BattleReplay.isServerSideReplay (Runtime property descriptor)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay._BattleReplay__gotoBoundMode (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay._BattleReplay__enableInGameEffects (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.setAmmoSetting (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.record (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.disableTimeWarp (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_PROPERTY** -> BattleReplay.BattleReplay.isPaused (Runtime property descriptor)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.resetArenaPeriod (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.timeWarp (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.handleKeyEvent (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_PROPERTY** -> BattleReplay.BattleReplay.isTimeWarpInProgress (Runtime property descriptor)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.onReplayTerminated (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.printAIMType (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.handleMouseEvent (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay._BattleReplay__logSVNInfo (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.getArenaPeriod (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay._BattleReplay__onAmmoButtonPressed (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay._BattleReplay__getArenaVehiclesInfo (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.loadServerSettings (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_PROPERTY** -> BattleReplay.BattleReplay.isLoading (Runtime property descriptor)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay._BattleReplay__onArenaPeriodChange (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.setConsumablesPosition (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.getPlaybackSpeedIdx (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_PROPERTY** -> BattleReplay.BattleReplay.rewind (Runtime property descriptor)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.isVehicleChanging (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.destroy (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.play (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay._BattleReplay__timeWarp (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.onSniperModeChanged (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.onReplayMetaData (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.setGunRotatorTargetPoint (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.getGunMarkerParams (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.setArenaStatisticsStr (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.getAutoStartFileName (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.getGunRotatorTargetPoint (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_PROPERTY** -> BattleReplay.BattleReplay.isAutoRecordingEnabled (Runtime property descriptor)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.enableAutoRecordingBattles (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_PROPERTY** -> BattleReplay.BattleReplay.isClientReady (Runtime property descriptor)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.getControlMode (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.setSetting (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_PROPERTY** -> BattleReplay.BattleReplay.currentTime (Runtime property descriptor)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.setServerSetting (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.onPlayerVehicleIDChanged (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.getSpaceID (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.onSetEquipmentId (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_METHOD** -> BattleReplay.BattleReplay.isNeedToPlay (Runtime class dictionary)
- BattleReplay.BattleReplay - **DECLARES_PROPERTY** -> BattleReplay.BattleReplay.isNormalSpeed (Runtime property descriptor)
- BattleReplay - **IMPORTS** -> BWReplay (Runtime module namespace reference)
- BattleReplay - **IMPORTS** -> copy (Runtime module namespace reference)
- BattleReplay - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- BattleReplay.IGameplayLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BattleReplay.IGameplayLogic - **DECLARES_METHOD** -> BattleReplay.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- BattleReplay.IGameplayLogic - **DECLARES_METHOD** -> BattleReplay.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- BattleReplay.IGameplayLogic - **DECLARES_METHOD** -> BattleReplay.IGameplayLogic.quitFromGame (Runtime class dictionary)
- BattleReplay.IGameplayLogic - **DECLARES_METHOD** -> BattleReplay.IGameplayLogic.stop (Runtime class dictionary)
- BattleReplay.IGameplayLogic - **DECLARES_METHOD** -> BattleReplay.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- BattleReplay.IGameplayLogic - **DECLARES_METHOD** -> BattleReplay.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- BattleReplay.IGameplayLogic - **DECLARES_METHOD** -> BattleReplay.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- BattleReplay.IGameplayLogic - **DECLARES_METHOD** -> BattleReplay.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- BattleReplay.IGameplayLogic - **DECLARES_METHOD** -> BattleReplay.IGameplayLogic.tick (Runtime class dictionary)
- BattleReplay.IGameplayLogic - **DECLARES_METHOD** -> BattleReplay.IGameplayLogic.postStateEvent (Runtime class dictionary)
- BattleReplay.IGameplayLogic - **DECLARES_METHOD** -> BattleReplay.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- BattleReplay.IGameplayLogic - **DECLARES_METHOD** -> BattleReplay.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- BattleReplay.IGameplayLogic - **DECLARES_METHOD** -> BattleReplay.IGameplayLogic.start (Runtime class dictionary)
- BattleReplay.IGameplayLogic - **DECLARES_METHOD** -> BattleReplay.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- BattleReplay.IGameplayLogic - **DECLARES_METHOD** -> BattleReplay.IGameplayLogic.addStateObserver (Runtime class dictionary)
- BattleReplay - **IMPORTS** -> logging (Runtime module namespace reference)
- BattleReplay.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- BattleReplay - **IMPORTS** -> gui.app_loader.settings (Runtime module namespace reference)
- BattleReplay - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)
- BattleReplay - **IMPORTS** -> helpers.EffectsList (Runtime module namespace reference)
- BattleReplay - **EXPOSES_RUNTIME_INSTANCE** -> ReplayEvents._ReplayEvents (Instance found in module global namespace)
- BattleReplay.AvatarInfo - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- BattleReplay - **IMPORTS** -> TriggersManager (Runtime module namespace reference)
- BattleReplay - **IMPORTS** -> ArenaType (Runtime module namespace reference)
- BattleReplay - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- BattleReplay.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BattleReplay.IAppLoader - **DECLARES_METHOD** -> BattleReplay.IAppLoader.changeSpace (Runtime class dictionary)
- BattleReplay.IAppLoader - **DECLARES_METHOD** -> BattleReplay.IAppLoader.getWaitingWorker (Runtime class dictionary)
- BattleReplay.IAppLoader - **DECLARES_METHOD** -> BattleReplay.IAppLoader.createBattle (Runtime class dictionary)
- BattleReplay.IAppLoader - **DECLARES_METHOD** -> BattleReplay.IAppLoader.switchAccountEntity (Runtime class dictionary)
- BattleReplay.IAppLoader - **DECLARES_METHOD** -> BattleReplay.IAppLoader.attachCursor (Runtime class dictionary)
- BattleReplay.IAppLoader - **DECLARES_METHOD** -> BattleReplay.IAppLoader.getAppStateID (Runtime class dictionary)
- BattleReplay.IAppLoader - **DECLARES_METHOD** -> BattleReplay.IAppLoader.fini (Runtime class dictionary)
- BattleReplay.IAppLoader - **DECLARES_METHOD** -> BattleReplay.IAppLoader.createLobby (Runtime class dictionary)
- BattleReplay.IAppLoader - **DECLARES_METHOD** -> BattleReplay.IAppLoader.detachCursor (Runtime class dictionary)
- BattleReplay.IAppLoader - **DECLARES_METHOD** -> BattleReplay.IAppLoader.showLobby (Runtime class dictionary)
- BattleReplay.IAppLoader - **DECLARES_METHOD** -> BattleReplay.IAppLoader.getSpaceID (Runtime class dictionary)
- BattleReplay.IAppLoader - **DECLARES_METHOD** -> BattleReplay.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- BattleReplay.IAppLoader - **DECLARES_METHOD** -> BattleReplay.IAppLoader.syncCursor (Runtime class dictionary)
- BattleReplay.IAppLoader - **DECLARES_METHOD** -> BattleReplay.IAppLoader.destroyLobby (Runtime class dictionary)
- BattleReplay.IAppLoader - **DECLARES_METHOD** -> BattleReplay.IAppLoader.getDefBattleApp (Runtime class dictionary)
- BattleReplay.IAppLoader - **DECLARES_METHOD** -> BattleReplay.IAppLoader.init (Runtime class dictionary)
- BattleReplay.IAppLoader - **DECLARES_METHOD** -> BattleReplay.IAppLoader.getApp (Runtime class dictionary)
- BattleReplay.IAppLoader - **DECLARES_METHOD** -> BattleReplay.IAppLoader.handleKey (Runtime class dictionary)
- BattleReplay.IAppLoader - **DECLARES_METHOD** -> BattleReplay.IAppLoader.destroyBattle (Runtime class dictionary)
- BattleReplay.SimulatedAoI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BattleReplay.SimulatedAoI - **DECLARES_METHOD** -> BattleReplay.SimulatedAoI.reset (Runtime class dictionary)
- BattleReplay.SimulatedAoI - **DECLARES_METHOD** -> BattleReplay.SimulatedAoI.changeVehicle (Runtime class dictionary)
- BattleReplay.SimulatedAoI - **DECLARES_METHOD** -> BattleReplay.SimulatedAoI.flush (Runtime class dictionary)
- BattleReplay.SimulatedAoI - **DECLARES_METHOD** -> BattleReplay.SimulatedAoI.handleAoIEvent (Runtime class dictionary)
- BattleReplay - **IMPORTS** -> os (Runtime module namespace reference)
- BattleReplay - **IMPORTS** -> Event (Runtime module namespace reference)
- BattleReplay.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.getCredentials (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.getRegionCode (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.getServerSettings (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_PROPERTY** -> BattleReplay.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.isAccountComplete (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.getPeripheryName (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.setCredentials (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.update (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.setServerSettings (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.setAccountComplete (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.getBattlesCount (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.clear (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.getGuiCtx (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- BattleReplay.ILobbyContext - **DECLARES_PROPERTY** -> BattleReplay.ILobbyContext.collectUiStats (Runtime property descriptor)
- BattleReplay.ILobbyContext - **DECLARES_METHOD** -> BattleReplay.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)