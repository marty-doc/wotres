# gui.game_control.special_sound_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.game_control.special_sound_ctrl
- **Objects:** 209
- **Updated:** 2026-12-02 11:05:31

## Objects

### gui.game_control.special_sound_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/special_sound_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "AltVoicesSetting", 
    "CREW_GENDER_SWITCHES", 
    "CURRENT_REALM", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "ISettingsCore", 
    "ISpecialSoundCtrl", 
    "ITEM_DEFS_PATH", 
    "NO_CREW_SKIN_ID", 
    "NO_CREW_SKIN_SOUND_SET", 
    "Outfit", 
    "ResMgr", 
    "SPECIAL_VOICE_TAG", 
    "SoundGroups", 
    "SpecialSoundCtrl", 
    "VehicleDescr", 
    "_FULL_CREW_CONDITION", 
    "_VoiceoverParams", 
    "_XML_PATH", 
    "_genderStrToSwitch", 
    "_isFullCrewCheckers", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "g_playerEvents", 
    "isDarjeelingCrewCompleted", 
    "isErwinCrewCompleted", 
    "isHW25CrewCNCompleted", 
    "isHW25CrewCompleted", 
    "isMihoCrewCompleted", 
    "isMikaCrewCompleted", 
    "isNakajimaCrewCompleted", 
    "isWitchesCrewCompleted", 
    "isYhaCrewCompleted", 
    "logging", 
    "namedtuple", 
    "nations", 
    "settings_constants", 
    "tankmen", 
    "viewitems"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.AltVoicesSetting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "ALT_VOICES_PREVIEW", 
    "DEFAULT_IDX", 
    "PREVIEW_SOUNDS_COUNT", 
    "SOUND_MODE_TYPE", 
    "_AltVoicesSetting__applyNationalMode", 
    "_AltVoicesSetting__applyRegularMode", 
    "_AltVoicesSetting__getSoundModeType", 
    "_AltVoicesSetting__getSoundModesList", 
    "_AltVoicesSetting__specialSounds", 
    "_get", 
    "_getOptions", 
    "_set", 
    "app", 
    "clearPreviewSound", 
    "fini", 
    "getDefaultValue", 
    "getSystemModeType", 
    "isOptionEnabled", 
    "isSoundModeValid", 
    "playPreview", 
    "playPreviewSound", 
    "preview", 
    "revert", 
    "setSystemValue"
  ], 
  "bases": [
    "account_helpers.settings_core.options.StorageDumpSetting"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.AltVoicesSetting.SOUND_MODE_TYPE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables

### gui.game_control.special_sound_ctrl.AltVoicesSetting._AltVoicesSetting__applyNationalMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables

### gui.game_control.special_sound_ctrl.AltVoicesSetting._AltVoicesSetting__applyRegularMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables

### gui.game_control.special_sound_ctrl.AltVoicesSetting._AltVoicesSetting__getSoundModeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables

### gui.game_control.special_sound_ctrl.AltVoicesSetting._AltVoicesSetting__getSoundModesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables

### gui.game_control.special_sound_ctrl.AltVoicesSetting._get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.AltVoicesSetting._getOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.AltVoicesSetting._set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.AltVoicesSetting.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.AltVoicesSetting.clearPreviewSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.AltVoicesSetting.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.AltVoicesSetting.getDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.AltVoicesSetting.getSystemModeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.game_control.special_sound_ctrl.AltVoicesSetting.isOptionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.AltVoicesSetting.isSoundModeValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables

### gui.game_control.special_sound_ctrl.AltVoicesSetting.playPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.AltVoicesSetting.playPreviewSound

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.AltVoicesSetting.preview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.AltVoicesSetting.revert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.AltVoicesSetting.setSystemValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Platform and System Integration

### gui.game_control.special_sound_ctrl.CREW_GENDER_SWITCHES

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

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.game_control.special_sound_ctrl.CURRENT_REALM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

EU

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.IBattleSessionProvider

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

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Controls and Input

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Security and Validation

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Replays and Battle Recording

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Visual Effects, Equipment and Consumables

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Ballistics and Shells, Battle Logic, Equipment and Consumables

### gui.game_control.special_sound_ctrl.ILobbyContext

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

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.game_control.special_sound_ctrl.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Clans and Team Play, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.game_control.special_sound_ctrl.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl.ISettingsCore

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

**Additional Topics:** Sound and Audio, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.special_sound_ctrl.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.special_sound_ctrl.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.special_sound_ctrl.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.special_sound_ctrl.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.special_sound_ctrl.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.special_sound_ctrl.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.special_sound_ctrl.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.special_sound_ctrl.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.special_sound_ctrl.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.special_sound_ctrl.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.special_sound_ctrl.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.special_sound_ctrl.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.special_sound_ctrl.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.special_sound_ctrl.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.special_sound_ctrl.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.special_sound_ctrl.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.special_sound_ctrl.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.special_sound_ctrl.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Equipment and Consumables, Resources and Configuration

### gui.game_control.special_sound_ctrl.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.special_sound_ctrl.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.special_sound_ctrl.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.special_sound_ctrl.ISpecialSoundCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "arenaMusicSetup", 
    "checkTagForSpecialVoice", 
    "getVoiceoverByTankmanTagOrVehicle", 
    "getVoiceoverSpecialModesByTag", 
    "setPlayerVehicle", 
    "specialVoice"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.ISpecialSoundCtrl.arenaMusicSetup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.game_control.special_sound_ctrl.ISpecialSoundCtrl.checkTagForSpecialVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Vehicles, Equipment and Consumables

### gui.game_control.special_sound_ctrl.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables

### gui.game_control.special_sound_ctrl.ISpecialSoundCtrl.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclePublicInfo, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Vehicles

### gui.game_control.special_sound_ctrl.ISpecialSoundCtrl.specialVoice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.ISpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.ITEM_DEFS_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, File System and Packages

### gui.game_control.special_sound_ctrl.NO_CREW_SKIN_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.game_control.special_sound_ctrl.NO_CREW_SKIN_SOUND_SET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "_Outfit__getTypeRegions", 
    "_Outfit__itemsCounter", 
    "_Outfit__styleProgressionLevel", 
    "_Outfit__styleSerialNumber", 
    "_construct", 
    "_containers", 
    "_id", 
    "_originalCDT", 
    "_styleDescr", 
    "_validateVehicle", 
    "_vehicleCD", 
    "adjust", 
    "chassis", 
    "clear", 
    "containers", 
    "copy", 
    "customizationDisplayType", 
    "diff", 
    "discard", 
    "getContainer", 
    "gun", 
    "has", 
    "hull", 
    "id", 
    "invalidate", 
    "invalidateItemsCounter", 
    "isEmpty", 
    "isEqual", 
    "items", 
    "itemsCounter", 
    "itemsFull", 
    "misc", 
    "modelsSet", 
    "originalCustomizationDisplayType", 
    "pack", 
    "patch", 
    "progressionLevel", 
    "removePreview", 
    "removeStyle", 
    "serialNumber", 
    "setContainer", 
    "setProgressionLevel", 
    "setSerialNumber", 
    "slots", 
    "slotsData", 
    "style", 
    "turret", 
    "vehicleCD"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.HasStrCD"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit._Outfit__getTypeRegions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit._construct

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit._validateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Security and Validation, Vehicles

### gui.game_control.special_sound_ctrl.Outfit.adjust

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Vehicle Physics and Movement

### gui.game_control.special_sound_ctrl.Outfit.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit.containers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit.customizationDisplayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.game_control.special_sound_ctrl.Outfit.diff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit.discard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit.getContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Turrets and Guns

### gui.game_control.special_sound_ctrl.Outfit.has

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit.hull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Security and Validation

### gui.game_control.special_sound_ctrl.Outfit.invalidateItemsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Statistics and Analytics, Sound and Audio, Equipment and Consumables, Security and Validation

### gui.game_control.special_sound_ctrl.Outfit.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit.isEqual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit.itemsCounter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Statistics and Analytics, Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit.itemsFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit.misc

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit.modelsSet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit.originalCustomizationDisplayType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.game_control.special_sound_ctrl.Outfit.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit.patch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit.progressionLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Progression and Economy

### gui.game_control.special_sound_ctrl.Outfit.removePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit.removeStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Vehicle Customization, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit.serialNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit.setContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit.setProgressionLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Progression and Economy

### gui.game_control.special_sound_ctrl.Outfit.setSerialNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit.slots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit.slotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit.style

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Vehicle Customization, Equipment and Consumables

### gui.game_control.special_sound_ctrl.Outfit.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Turrets and Guns

### gui.game_control.special_sound_ctrl.Outfit.vehicleCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Vehicles

### gui.game_control.special_sound_ctrl.SPECIAL_VOICE_TAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 76, 
  "attribute_names": [
    "ALICE", 
    "ALL", 
    "BATTLE_OF_BLOGGERS", 
    "BATTLE_OF_BLOGGERS_2021", 
    "BPH_2022", 
    "BP_12_M", 
    "BP_13", 
    "BP_14_M", 
    "BP_15_M", 
    "BP_16_M", 
    "BP_17_DC_M", 
    "BP_18_M", 
    "BP_18_NM", 
    "BP_19_M", 
    "BP_20_M", 
    "BP_21_M", 
    "BP_21_NM", 
    "BP_H2", 
    "BP_H4", 
    "BP_H5", 
    "BP_H6", 
    "BUFFON", 
    "CELEBRITY_2021", 
    "CELEBRITY_2022", 
    "CELEBRITY_2023", 
    "CELEBRITY_2024", 
    "CELEBRITY_2025", 
    "CELEBRITY_2026", 
    "CELEBRITY_2027", 
    "CTM_24", 
    "CYGAN", 
    "DARJEELING", 
    "DAY_OF_COSMONAUTICS_21", 
    "EDELWEISS", 
    "ERIKA", 
    "ERWIN", 
    "FR_SPARK", 
    "G_I_JOE_2022", 
    "G_I_JOE_TWITCH_2021", 
    "HAND_OF_BLOOD", 
    "HW25_DA_KUN_CN", 
    "HW25_LU_JUN_CN", 
    "HW25_MAILAND", 
    "HW25_MOUZ_AKROBAT", 
    "HW25_PANCHEZHANG_CN", 
    "HW25_QUICKYBABY", 
    "HW25_SKILL4LTU", 
    "HW25_TITI_CN", 
    "JAGER_MAILAND", 
    "JAGER_MOUZAKROBAT", 
    "KEI", 
    "MARTY_VOLE", 
    "MIHO", 
    "MIKA", 
    "MT_LB_1", 
    "MT_LB_4", 
    "NAKAJIMA", 
    "NAMELESS", 
    "OFFSPRING", 
    "QUICKY_BABY", 
    "RACER", 
    "RACER_EN", 
    "SABATON", 
    "SABATON_2021", 
    "SKILL_4_LTU", 
    "TALKTOME_GOOSE", 
    "WHITE_TIGER_EVENT_2021", 
    "WHITE_TIGER_EVENT_2022", 
    "WHITE_TIGER_EVENT_2023", 
    "WHITE_TIGER_EVENT_2024", 
    "WITCHES_CREW", 
    "YHA"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_SpecialSoundCtrl__getSpecialModeForCrew", 
    "_SpecialSoundCtrl__lobbyContext", 
    "_SpecialSoundCtrl__onAvatarBecomeNonPlayer", 
    "_SpecialSoundCtrl__readSpecialVoices", 
    "_SpecialSoundCtrl__sessionProvider", 
    "_SpecialSoundCtrl__setArenaMusicByStyle", 
    "_SpecialSoundCtrl__setSpecialVoice", 
    "_SpecialSoundCtrl__setSpecialVoiceByCommanderSkinID", 
    "_SpecialSoundCtrl__setSpecialVoiceByTankmen", 
    "_SpecialSoundCtrl__setSpecialVoiceByVehicle", 
    "_SpecialSoundCtrl__setVoiceoverByVehicleOrTankman", 
    "_SpecialSoundCtrl__settingsCore", 
    "arenaMusicSetup", 
    "checkTagForSpecialVoice", 
    "fini", 
    "getVoiceoverByTankmanTagOrVehicle", 
    "getVoiceoverSpecialModesByTag", 
    "init", 
    "setPlayerVehicle", 
    "specialVoice"
  ], 
  "bases": [
    "skeletons.gui.game_control.ISpecialSoundCtrl"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__getSpecialModeForCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag, vehicleType, crewGroups)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__onAvatarBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__readSpecialVoices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__setArenaMusicByStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclePublicInfo, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__setSpecialVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__setSpecialVoiceByCommanderSkinID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFemale, commanderSkinID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__setSpecialVoiceByTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType, crewGroups)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Vehicles

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__setSpecialVoiceByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Vehicles

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__setVoiceoverByVehicleOrTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclePublicInfo, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Vehicles, Equipment and Consumables

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl.arenaMusicSetup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl.checkTagForSpecialVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Vehicles, Equipment and Consumables

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl.getVoiceoverSpecialModesByTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclePublicInfo, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Vehicles

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl.specialVoice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.VehicleDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr=, typeID=, typeName=, xmlPath=, extData=, forceUpdateAttrs=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl._FULL_CREW_CONDITION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

isFullCrew

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.game_control.special_sound_ctrl._VoiceoverParams

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_VoiceoverParams(languageMode, genderSwitch, onlyInNational)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "genderSwitch", 
    "languageMode", 
    "onlyInNational"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl._VoiceoverParams._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl._VoiceoverParams"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl._VoiceoverParams._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _VoiceoverParams object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl._VoiceoverParams"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl._VoiceoverParams._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _VoiceoverParams object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.special_sound_ctrl._VoiceoverParams"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl._VoiceoverParams.genderSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl._VoiceoverParams"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl._VoiceoverParams.languageMode

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl._VoiceoverParams"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.game_control.special_sound_ctrl._VoiceoverParams.onlyInNational

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl._VoiceoverParams"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl._XML_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/special_voices.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, File System and Packages

### gui.game_control.special_sound_ctrl._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Logging and Diagnostics

### gui.game_control.special_sound_ctrl.g_playerEvents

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

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### gui.game_control.special_sound_ctrl.isDarjeelingCrewCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType, tankmenGroups)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.game_control.special_sound_ctrl.isErwinCrewCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType, tankmenGroups)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.game_control.special_sound_ctrl.isHW25CrewCNCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType, tankmenGroups)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.game_control.special_sound_ctrl.isHW25CrewCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType, tankmenGroups)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.game_control.special_sound_ctrl.isMihoCrewCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType, tankmenGroups)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.game_control.special_sound_ctrl.isMikaCrewCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType, tankmenGroups)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.game_control.special_sound_ctrl.isNakajimaCrewCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType, tankmenGroups)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.game_control.special_sound_ctrl.isWitchesCrewCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType, tankmenGroups)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.game_control.special_sound_ctrl.isYhaCrewCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType, tankmenGroups)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables

### gui.game_control.special_sound_ctrl.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.game_control.special_sound_ctrl.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

## Relationships

- gui.game_control.special_sound_ctrl.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SPECIAL_VOICE_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.special_sound_ctrl.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.special_sound_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.ISettingsCore.isReady (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ISettingsCore.applySetting (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ISettingsCore.fini (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ISettingsCore.packSettings (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ISettingsCore.clear (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ISettingsCore.init (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ISettingsCore.getSetting (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.ISettingsCore.storages (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.ISettingsCore.options (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ISettingsCore.applySettings (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.game_control.special_sound_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.game_control.special_sound_ctrl.AltVoicesSetting - **INHERITS** -> account_helpers.settings_core.options.StorageDumpSetting (Runtime class __bases__)
- gui.game_control.special_sound_ctrl.AltVoicesSetting - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.AltVoicesSetting.clearPreviewSound (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.AltVoicesSetting.getDefaultValue (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.AltVoicesSetting._AltVoicesSetting__applyNationalMode (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.AltVoicesSetting.fini (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.AltVoicesSetting._get (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.AltVoicesSetting.setSystemValue (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.AltVoicesSetting._AltVoicesSetting__getSoundModeType (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.AltVoicesSetting._set (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.AltVoicesSetting.SOUND_MODE_TYPE (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.AltVoicesSetting.playPreview (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.AltVoicesSetting._getOptions (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.AltVoicesSetting._AltVoicesSetting__applyRegularMode (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.AltVoicesSetting.isOptionEnabled (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.AltVoicesSetting.getSystemModeType (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.AltVoicesSetting.revert (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.AltVoicesSetting.playPreviewSound (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.AltVoicesSetting.isSoundModeValid (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.AltVoicesSetting._AltVoicesSetting__getSoundModesList (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.AltVoicesSetting.preview (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.AltVoicesSetting.app (Runtime property descriptor)
- gui.game_control.special_sound_ctrl._VoiceoverParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.special_sound_ctrl._VoiceoverParams - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl._VoiceoverParams._make (Runtime class dictionary)
- gui.game_control.special_sound_ctrl._VoiceoverParams - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl._VoiceoverParams.onlyInNational (Runtime property descriptor)
- gui.game_control.special_sound_ctrl._VoiceoverParams - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl._VoiceoverParams.genderSwitch (Runtime property descriptor)
- gui.game_control.special_sound_ctrl._VoiceoverParams - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl._VoiceoverParams._replace (Runtime class dictionary)
- gui.game_control.special_sound_ctrl._VoiceoverParams - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl._VoiceoverParams._asdict (Runtime class dictionary)
- gui.game_control.special_sound_ctrl._VoiceoverParams - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl._VoiceoverParams.languageMode (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.Outfit - **INHERITS** -> gui.shared.gui_items.gui_item.HasStrCD (Runtime class __bases__)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.Outfit.setContainer (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.Outfit.invalidate (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.Outfit.setSerialNumber (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.Outfit.invalidateItemsCounter (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.Outfit.misc (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.Outfit.diff (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.Outfit.slots (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.Outfit.id (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.Outfit.style (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.Outfit._validateVehicle (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.Outfit._construct (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.Outfit.turret (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.Outfit.getContainer (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.Outfit.isEmpty (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.Outfit.removePreview (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.Outfit.vehicleCD (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.Outfit.has (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.Outfit.containers (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.Outfit.customizationDisplayType (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.Outfit.itemsCounter (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.Outfit.hull (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.Outfit.chassis (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.Outfit.modelsSet (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.Outfit.copy (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.Outfit.progressionLevel (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.Outfit.items (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.Outfit.clear (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.Outfit.serialNumber (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.Outfit.gun (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.Outfit.patch (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.Outfit._Outfit__getTypeRegions (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.Outfit.adjust (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.Outfit.removeStyle (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.Outfit.setProgressionLevel (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.Outfit.slotsData (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.Outfit.isEqual (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.Outfit.discard (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.Outfit.itemsFull (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.Outfit.originalCustomizationDisplayType (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.Outfit - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.Outfit.pack (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISpecialSoundCtrl - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.special_sound_ctrl.ISpecialSoundCtrl - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ISpecialSoundCtrl.setPlayerVehicle (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISpecialSoundCtrl - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.ISpecialSoundCtrl.specialVoice (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.ISpecialSoundCtrl - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.ISpecialSoundCtrl.arenaMusicSetup (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.ISpecialSoundCtrl - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ISpecialSoundCtrl.checkTagForSpecialVoice (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISpecialSoundCtrl - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISpecialSoundCtrl - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag (Runtime class dictionary)
- gui.game_control.special_sound_ctrl - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.game_control.special_sound_ctrl - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.game_control.special_sound_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.special_sound_ctrl.CREW_GENDER_SWITCHES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.special_sound_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.special_sound_ctrl - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.game_control.special_sound_ctrl - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.game_control.special_sound_ctrl - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- gui.game_control.special_sound_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.special_sound_ctrl - **IMPORTS** -> account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl - **INHERITS** -> skeletons.gui.game_control.ISpecialSoundCtrl (Runtime class __bases__)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__setSpecialVoiceByCommanderSkinID (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.SpecialSoundCtrl.setPlayerVehicle (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__getSpecialModeForCrew (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.SpecialSoundCtrl.specialVoice (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__setSpecialVoice (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.SpecialSoundCtrl.fini (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__setVoiceoverByVehicleOrTankman (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__setSpecialVoiceByVehicle (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__onAvatarBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__setSpecialVoiceByTankmen (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__readSpecialVoices (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.SpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.SpecialSoundCtrl.init (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl - **DECLARES_PROPERTY** -> gui.game_control.special_sound_ctrl.SpecialSoundCtrl.arenaMusicSetup (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__setArenaMusicByStyle (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.SpecialSoundCtrl.getVoiceoverSpecialModesByTag (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl - **DECLARES_METHOD** -> gui.game_control.special_sound_ctrl.SpecialSoundCtrl.checkTagForSpecialVoice (Runtime class dictionary)