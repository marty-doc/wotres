# AvatarInputHandler.kill_cam_modes

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/AvatarInputHandler.kill_cam_modes
- **Objects:** 350
- **Updated:** 2026-12-02 10:56:42

## Objects

### AvatarInputHandler.kill_cam_modes

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/kill_cam_modes.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 68, 
  "attribute_names": [
    "ANIMATION_DURATION_BEFORE_SHOT", 
    "ARENA_PERIOD", 
    "ATTACK_REASON", 
    "ATTACK_REASONS", 
    "AccountSettings", 
    "ArcadeCamera", 
    "BattleReplay", 
    "BigWorld", 
    "CM", 
    "CTRL_MODE_NAME", 
    "CallbackDelayer", 
    "DEFAULT_GUN_INSTALLATION_INDEX", 
    "DeathCamEvent", 
    "GUI", 
    "IBattleFieldController", 
    "IBattleSessionProvider", 
    "IControlMode", 
    "Keys", 
    "KillCamMode", 
    "KillCamera", 
    "KillModeBase", 
    "LOOK_AT_KILLER_DURATION", 
    "LookAtKillerMode", 
    "Math", 
    "POSTMORTEM_MODIFIERS", 
    "PostmortemDelay", 
    "SimulatedScene", 
    "SimulationAvailability", 
    "StartCamDirection", 
    "VIEW_ALIAS", 
    "WHEELED_DEATH_DELAY_COUNT", 
    "_BLACK_BG_IMG", 
    "_BLOCKED_ACTIONS", 
    "_BLOCKED_KEYS", 
    "_KILL_CAM_WAIT_TIME", 
    "_LEAVE_KILLER_VISION_FADE_TIME", 
    "_LOOK_AT_KILLER_DURATION_LEGACY", 
    "_LOOK_AT_KILLER_SUBSTITUTE_WAIT_TIME", 
    "_NO_SKIP_DEATH_CAM_DURATION", 
    "_PARTICLES_DURATION_AFTER_SHOT", 
    "_PAUSE_BUTTON_COOLDOWN", 
    "_PREPARE_KILLER_VISION_FADE_TIME", 
    "_RADIUS", 
    "_RADIUS_ALPHA", 
    "_SHOW_DEAD_TANK_FADE_TIME", 
    "_SHOW_KILLER_VISION_FADE_TIME", 
    "_SKIP_KILL_CAM_BEFORE_AUTORESPAWN_TIME", 
    "_START_VISION_DELAY", 
    "_TIME_BEFORE_FOLLOW_TANK", 
    "_WHEELED_VEHICLE_POSTMORTEM_DELAY", 
    "_logger", 
    "_readCameraTransitionSettings", 
    "absolute_import", 
    "constants", 
    "dependency", 
    "g_playerEvents", 
    "logging", 
    "math_utils", 
    "noexcept", 
    "typing", 
    "uniprof", 
    "weakref"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.ARENA_PERIOD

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.ATTACK_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 71, 
  "attribute_names": [
    "ABILITY_ASSIST_BLIZZARD", 
    "ABILITY_ASSIST_BUFF", 
    "ABILITY_ASSIST_SONAR", 
    "ADAPTATION_HEALTH_RESTORE", 
    "ARTILLERY_EQ", 
    "ARTILLERY_PROTECTION", 
    "ARTILLERY_SECTOR", 
    "BASE_DEFENDER_BONUS", 
    "BATTLESHIP", 
    "BERSERKER", 
    "BLIZZARD_ABILITY", 
    "BOMBERS", 
    "BOMBER_EQ", 
    "BRANDER_RAM", 
    "BUNKER_DESTROYED", 
    "CGF_WORLD", 
    "CLING_BRANDER", 
    "CLING_BRANDER_RAM", 
    "CORRODING_SHOT", 
    "DAMAGE_ZONE", 
    "DART", 
    "DEATH_ZONE", 
    "DESTROYER", 
    "DROWNING", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FORT_ARTILLERY_EQ", 
    "GAS_ATTACK", 
    "HE_ROCKET", 
    "LS_ABILITY_AOE_DAMAGE", 
    "LS_ABILITY_IGNITE", 
    "LS_ABILITY_VAMPIRE", 
    "LS_BOMBER_EXPLOSION", 
    "LS_DEATH_PIT", 
    "LS_EXTRA_DAMAGE_SITUATIONAL", 
    "LS_LEAVER", 
    "LS_OBELISK_DAMAGE_TRANSFER", 
    "LS_PASSIVE_IGNITE", 
    "LS_PASSIVE_VAMPIRE", 
    "LS_PHASE_TIMER", 
    "LS_SHOT_AOE_DAMAGE", 
    "LS_SHOT_AOE_DRAIN_ENEMY_HP", 
    "LS_SHOT_AOE_STUN", 
    "MANUAL", 
    "MINEFIELD_EQ", 
    "MINEFIELD_ZONE", 
    "MISSILE_DAMAGE", 
    "NONE", 
    "OVERHEAT_EXECUTE", 
    "OVERTURN", 
    "RAGE", 
    "RAM", 
    "RECOVERY", 
    "REDIRECTED_DAMAGE", 
    "SHOT", 
    "SLAVE_BOT_DAMAGED", 
    "SMOKE", 
    "SNOWSTORM", 
    "SONAR_ABILITY", 
    "SPAWNED_BOT_EXPLOSION", 
    "STATIC_DEATH_ZONE", 
    "THUNDER_STRIKE", 
    "ULTIMATE", 
    "VEHICLE_EXPLOSION", 
    "WORLD_COLLISION", 
    "getIndex", 
    "getValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.ATTACK_REASON.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, attackReason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ATTACK_REASON"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.ATTACK_REASON.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ATTACK_REASON"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.kill_cam_modes.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Controls and Input, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.ArcadeCamera

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 89, 
  "attribute_names": [
    "REASONS_AFFECT_CAMERA_DIRECTLY", 
    "_ArcadeCamera__adjustMinDistForShotPointCalc", 
    "_ArcadeCamera__applyNoiseImpulse", 
    "_ArcadeCamera__calcAimMatrix", 
    "_ArcadeCamera__calcAimOffset", 
    "_ArcadeCamera__calcCurOscillatorAcceleration", 
    "_ArcadeCamera__calcFocalPoint", 
    "_ArcadeCamera__calcRelativeDist", 
    "_ArcadeCamera__calculateInputInertiaMinMax", 
    "_ArcadeCamera__changeZoomState", 
    "_ArcadeCamera__checkNewDistance", 
    "_ArcadeCamera__compareCurrStateSettingsKey", 
    "_ArcadeCamera__getAbsoluteDistRange", 
    "_ArcadeCamera__getVehicleMProv", 
    "_ArcadeCamera__hideCommanderCamHint", 
    "_ArcadeCamera__isSettingsEnabled", 
    "_ArcadeCamera__keepCameraOrientation", 
    "_ArcadeCamera__onRecreateDevice", 
    "_ArcadeCamera__setCamera", 
    "_ArcadeCamera__setCameraAimPoint", 
    "_ArcadeCamera__setCameraPosition", 
    "_ArcadeCamera__setVehicleMProv", 
    "_ArcadeCamera__settingsCache", 
    "_ArcadeCamera__setupCameraProviders", 
    "_ArcadeCamera__setupCameraTransition", 
    "_ArcadeCamera__startInputInertiaTransition", 
    "_ArcadeCamera__update", 
    "_ArcadeCamera__updateAdvancedCollision", 
    "_ArcadeCamera__updateAngles", 
    "_ArcadeCamera__updateCollideAnimator", 
    "_ArcadeCamera__updateLodBiasForTanks", 
    "_ArcadeCamera__updateOscillators", 
    "_DEFAULT_MAX_ACCELERATION_DURATION", 
    "_DYNAMIC_ENABLED", 
    "_FILTER_LENGTH", 
    "_FOCAL_POINT_CHANGE_SPEED", 
    "_FOCAL_POINT_MIN_DIFF", 
    "_MIN_REL_SPEED_ACC_SMOOTHING", 
    "_aimOffset", 
    "_cameraUpdate", 
    "_createCamera", 
    "_getConfigsKey", 
    "_getFovRatio", 
    "_getMouseSensitivitySettingKey", 
    "_handleSettingsChange", 
    "_makeCfg", 
    "_readBaseCfg", 
    "_readConfigs", 
    "_readUserCfg", 
    "_setDynamicCollisions", 
    "_updateCameraSettings", 
    "_updateProperties", 
    "_updateSettingsFromServer", 
    "aimingSystem", 
    "angles", 
    "applyDistantImpulse", 
    "applyImpulse", 
    "camera", 
    "cloneState", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableDynamicCamera", 
    "focusOnPos", 
    "getCameraDistance", 
    "getPivotSettings", 
    "getReasonsAffectCameraDirectly", 
    "getTargetMProv", 
    "handleKeyEvent", 
    "inputInertiaTeleport", 
    "isCamInTransition", 
    "isCameraDynamic", 
    "isInArcadeZoomState", 
    "reinitMatrix", 
    "reload", 
    "restartCameraTransition", 
    "setCameraDistance", 
    "setPivotSettings", 
    "setToVehicleDirection", 
    "setUserConfigValue", 
    "setYawPitch", 
    "shiftCamPos", 
    "update", 
    "vehicleMProv", 
    "writeUserPreferences"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.CameraWithSettings", 
    "helpers.CallbackDelayer.CallbackDelayer", 
    "helpers.CallbackDelayer.TimeDeltaMeter"
  ]
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__adjustMinDistForShotPointCalc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__applyNoiseImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noiseMagnitude)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__calcAimMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__calcAimOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oscillationsZoomMultiplier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__calcCurOscillatorAcceleration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__calcFocalPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotPoint, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__calcRelativeDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__calculateInputInertiaMinMax

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__changeZoomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eScrollDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__checkNewDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newDistance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__compareCurrStateSettingsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__getAbsoluteDistRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__getVehicleMProv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__hideCommanderCamHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Crew and Skills, Entities and Components

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__isSettingsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__keepCameraOrientation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Camera and View, Entities and Components

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__setCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__setCameraAimPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, relativeToVehiclePosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__setCameraPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, relativeToVehiclePosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__setVehicleMProv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleMProv)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__setupCameraProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleMProv)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__setupCameraTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__startInputInertiaTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__updateAdvancedCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__updateAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__updateCollideAnimator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Animation, Camera and View, Entities and Components

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__updateLodBiasForTanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__updateOscillators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._cameraUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._createCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._getConfigsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._getFovRatio

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._getMouseSensitivitySettingKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Controls and Input, Aiming and Accuracy, Camera and View, Entities and Components

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._handleSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._makeCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._readBaseCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._readConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._readUserCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._setDynamicCollisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._updateCameraSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newDist)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._updateProperties

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._updateSettingsFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Client-Server Communication, Entities and Components

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.aimingSystem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.angles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.applyDistantImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.applyImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.camera

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.cloneState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Damage and Destruction, Entities and Components

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.enable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.enableDynamicCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.focusOnPos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preferredPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.getCameraDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.getPivotSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.getReasonsAffectCameraDirectly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.getTargetMProv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Events and Handlers, Controls and Input, Aiming and Accuracy, Camera and View

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.inputInertiaTeleport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.isCamInTransition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.isCameraDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.isInArcadeZoomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.reinitMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.restartCameraTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.setCameraDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, distance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.setPivotSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, heightAboveBase, focusRadius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.setToVehicleDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.setUserConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.setYawPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, yaw, pitch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.shiftCamPos

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.vehicleMProv

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.writeUserPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.CTRL_MODE_NAME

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.CallbackDelayer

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

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Damage and Destruction, Entities and Components

### AvatarInputHandler.kill_cam_modes.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.DEFAULT_GUN_INSTALLATION_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.DeathCamEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BEFORE_SIMULATION", 
    "DEATH_CAM_HIDDEN", 
    "DEATH_CAM_SPECTATOR_MODE", 
    "DEATH_CAM_STATE", 
    "EventType", 
    "SIMULATION_EXCL_FADES", 
    "SIMULATION_INCL_FADES", 
    "State"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, Controls and Input

### AvatarInputHandler.kill_cam_modes.DeathCamEvent.EventType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.DeathCamEvent"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, Controls and Input

### AvatarInputHandler.kill_cam_modes.DeathCamEvent.State

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.DeathCamEvent"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, Controls and Input

### AvatarInputHandler.kill_cam_modes.IBattleFieldController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getAliveVehicles", 
    "setVehicleData", 
    "setVehicleHealth", 
    "setVehicleVisible", 
    "stopVehicleVisual"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleFieldController.getAliveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleFieldController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleFieldController.setVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleFieldController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleFieldController.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleFieldController"
}

**Additional Topics:** Entities and Components, Battle Logic, Damage and Destruction, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.IBattleFieldController.setVehicleVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, health)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleFieldController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleFieldController.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleFieldController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Controls and Input, Battle Logic, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.IControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "alwaysReceiveKeyEvents", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableSwitchAutorotationMode", 
    "getAimingMode", 
    "getDesiredShotPoint", 
    "getPreferredAutorotationMode", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isManualBind", 
    "isSelfVehicle", 
    "onAutorotationChanged", 
    "onMinimapClicked", 
    "onRecreateDevice", 
    "onSwitchViewpoint", 
    "prerequisites", 
    "resetAimingMode", 
    "resetGunMarkers", 
    "selectPlayer", 
    "selectViewPoint", 
    "setAimingMode", 
    "setForcedGuiControlMode", 
    "setGUIVisible", 
    "setGunMarkerFlag", 
    "setObservedVehicle", 
    "updateGunMarker", 
    "updateShootingStatus", 
    "updateTargetedEnemiesForGuns", 
    "updateTrajectory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.IControlMode.alwaysReceiveKeyEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.IControlMode.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.IControlMode.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IControlMode.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.IControlMode.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.IControlMode.enableSwitchAutorotationMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.IControlMode.getAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IControlMode.getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.IControlMode.getPreferredAutorotationMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.IControlMode.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.IControlMode.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.IControlMode.isManualBind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.IControlMode.isSelfVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.IControlMode.onAutorotationChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.IControlMode.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worldPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.kill_cam_modes.IControlMode.onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.IControlMode.onSwitchViewpoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, cameraPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.kill_cam_modes.IControlMode.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.IControlMode.resetAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IControlMode.resetGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IControlMode.selectPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.IControlMode.selectViewPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pointID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.kill_cam_modes.IControlMode.setAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IControlMode.setForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.IControlMode.setGUIVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.IControlMode.setGunMarkerFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, positive, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IControlMode.setObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.IControlMode.updateGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.IControlMode.updateShootingStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, canShoot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.IControlMode.updateTargetedEnemiesForGuns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.IControlMode.updateTrajectory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.KillCamMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_KillCamMode__displayKillCamAnimationEffects", 
    "_KillCamMode__enableEdgeDrawing", 
    "_KillCamMode__fadeAndLeaveKillCam", 
    "_KillCamMode__fadeAndPrepareKillCamData", 
    "_KillCamMode__fadeScreen", 
    "_KillCamMode__forceExitKillCamScene", 
    "_KillCamMode__initializeSimulationData", 
    "_KillCamMode__isDistanceFarEnough", 
    "_KillCamMode__isRicochet", 
    "_KillCamMode__notifyKillCamCtrl", 
    "_KillCamMode__onAllVehiclesLoaded", 
    "_KillCamMode__onArenaPeriodChanged", 
    "_KillCamMode__onRespawnInfoUpdate", 
    "_KillCamMode__onSwitchToPostmortem", 
    "_KillCamMode__onVehicleAnimationFinished", 
    "_KillCamMode__onVehicleRespawn", 
    "_KillCamMode__pauseResumeChanged", 
    "_KillCamMode__prepareAnimationsAndCam", 
    "_KillCamMode__setBlackScreen", 
    "_KillCamMode__simulatedSceneEnded", 
    "_KillCamMode__skipKillCam", 
    "_KillCamMode__startBlackScreen", 
    "_KillCamMode__startKillCamSimulation", 
    "_KillCamMode__startScreenFade", 
    "_KillCamMode__stopParticlesAfterShot", 
    "_canSkipKillCamera", 
    "_checkSimulationAvailability", 
    "_handleModeExecution", 
    "_leaveMode", 
    "_switchToCtrlMode", 
    "_validateRawSimulationData", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "handleReplayKeyEvent", 
    "isSelfVehicle", 
    "togglePauseKillCam"
  ], 
  "bases": [
    "AvatarInputHandler.kill_cam_modes.KillModeBase"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__displayKillCamAnimationEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Animation, Visual Effects, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__enableEdgeDrawing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__fadeAndLeaveKillCam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__fadeAndPrepareKillCamData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__fadeScreen

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__forceExitKillCamScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__initializeSimulationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__isDistanceFarEnough

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, simulationData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__isRicochet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__notifyKillCamCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__onAllVehiclesLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__onArenaPeriodChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__onRespawnInfoUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__onSwitchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noRespawnPossible, respawnAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__onVehicleAnimationFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__onVehicleRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__pauseResumeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pause)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__prepareAnimationsAndCam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__setBlackScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFadeToBlack)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__simulatedSceneEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__skipKillCam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, simulationAvailability)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__startBlackScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFadeToBlack, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__startKillCamSimulation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__startScreenFade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFadeToBlack, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__stopParticlesAfterShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.KillCamMode._canSkipKillCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.KillCamMode._checkSimulationAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillCamMode._handleModeExecution

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillCamMode._leaveMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillCamMode._switchToCtrlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetMode, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillCamMode._validateRawSimulationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawSimulationData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillCamMode.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillCamMode.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.KillCamMode.disable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillCamMode.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillCamMode.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.KillCamMode.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.KillCamMode.handleReplayKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.KillCamMode.isSelfVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillCamMode.togglePauseKillCam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillModeBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_KillModeBase__getRawSimulationData", 
    "_KillModeBase__onReceiveKillerID", 
    "_areBothTeamsAlive", 
    "_canShowKillerVisionInPeriod", 
    "_canSkipKillCamera", 
    "_canSwitchToAllyVehicle", 
    "_canSwitchToFreecam", 
    "_changeKillCamModeState", 
    "_checkSimulationAvailability", 
    "_handleModeExecution", 
    "_isFirstTenDeathsWheeledTank", 
    "_isKillByShot", 
    "_killerIsSpotted", 
    "_leaveMode", 
    "_switchToCtrlMode", 
    "_tryDecrementWheeledDeathCounter", 
    "_validateRawSimulationData", 
    "camera", 
    "create", 
    "curVehicleID", 
    "destroy", 
    "disable", 
    "enable", 
    "guiSessionProvider", 
    "handleKeyEvent", 
    "killCamCtrl", 
    "killCamState"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillModeBase._KillModeBase__getRawSimulationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillModeBase._KillModeBase__onReceiveKillerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillModeBase._areBothTeamsAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillModeBase._canShowKillerVisionInPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillModeBase._canSkipKillCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.KillModeBase._canSwitchToAllyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillModeBase._canSwitchToFreecam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillModeBase._changeKillCamModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillModeBase._checkSimulationAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillModeBase._handleModeExecution

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillModeBase._isFirstTenDeathsWheeledTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillModeBase._isKillByShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.KillModeBase._killerIsSpotted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.KillModeBase._leaveMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillModeBase._switchToCtrlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetMode, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillModeBase._tryDecrementWheeledDeathCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.KillModeBase._validateRawSimulationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawSimulationData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillModeBase.camera

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.KillModeBase.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillModeBase.curVehicleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.KillModeBase.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.KillModeBase.disable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillModeBase.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillModeBase.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.KillModeBase.killCamCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.KillModeBase.killCamState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.LOOK_AT_KILLER_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.PostmortemDelay

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "FADE_DELAY_TIME", 
    "KILLER_VEHICLE_CAMERA_DISTANCE", 
    "KILLER_VEHICLE_CAMERA_PIVOT_SETTINGS", 
    "KILLER_VEHICLE_PITCH_OFFSET", 
    "KILLER_VISION_TIME", 
    "_PostmortemDelay__cancelWait", 
    "_PostmortemDelay__fadeScreen", 
    "_PostmortemDelay__moveCameraTo", 
    "_PostmortemDelay__onContinueBattle", 
    "_PostmortemDelay__onKillerVisionFinished", 
    "_PostmortemDelay__onRoundFinished", 
    "_PostmortemDelay__onVehicleLeaveWorld", 
    "_PostmortemDelay__setCameraSettings", 
    "_PostmortemDelay__showChoiceWindow", 
    "_PostmortemDelay__startKillerVision", 
    "_PostmortemDelay__tryStartKillerVision", 
    "destroy", 
    "handleMouseEvent", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__cancelWait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__fadeScreen

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__moveCameraTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__onContinueBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__onKillerVisionFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__onRoundFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__onVehicleLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__setCameraSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__showChoiceWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__startKillerVision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__tryStartKillerVision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.PostmortemDelay.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.PostmortemDelay.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_modes.PostmortemDelay.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.PostmortemDelay.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.SimulatedScene

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_PostEffectsManager", 
    "_SimulatedScene__createSimulatedVehicle", 
    "_SimulatedScene__createSimulatedVehicles", 
    "_SimulatedScene__getMechanicsInfo", 
    "_SimulatedScene__getTurretAndGunLimits", 
    "_SimulatedScene__hideGameplayEntities", 
    "_SimulatedScene__isAttackerSPG", 
    "_SimulatedScene__isVehicleAnimationInProgress", 
    "_SimulatedScene__onAnimatorFinished", 
    "_SimulatedScene__onSimulatedSceneEnded", 
    "_SimulatedScene__pauseParticlesAndEffects", 
    "_SimulatedScene__pauseSequences", 
    "_SimulatedScene__prepareAnimations", 
    "_SimulatedScene__showGameplayEntities", 
    "_SimulatedScene__simulatedVehiclesAppearanceReady", 
    "_SimulatedScene__truncateMovementData", 
    "create", 
    "destroy", 
    "disableScene", 
    "displayEffects", 
    "enableScene", 
    "getMovementData", 
    "hideEdgeEffects", 
    "pauseOrResumeAnimations", 
    "saveKillSnapshot", 
    "setPendingShotID", 
    "simulatedKillerID", 
    "simulatedVictimID", 
    "startAnimations", 
    "updateParticlesTimeScale", 
    "updateVehicleEntities", 
    "vehicleLoaded"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.SimulatedScene._PostEffectsManager

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__createSimulatedVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__createSimulatedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__getMechanicsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, simVehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__getTurretAndGunLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, simVeh)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__hideGameplayEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__isAttackerSPG

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__isVehicleAnimationInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__onAnimatorFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__onSimulatedSceneEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__pauseParticlesAndEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isPause)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__pauseSequences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPaused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__prepareAnimations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__showGameplayEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__simulatedVehiclesAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__truncateMovementData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, movementDataT0, movementDataT1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.SimulatedScene.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.SimulatedScene.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.SimulatedScene.disableScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.SimulatedScene.displayEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.SimulatedScene.enableScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawSimulationData, trajectoryPoints, killerIsSpotted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.SimulatedScene.getMovementData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.SimulatedScene.hideEdgeEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.SimulatedScene.pauseOrResumeAnimations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPause)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.SimulatedScene.saveKillSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.SimulatedScene.setPendingShotID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.SimulatedScene.simulatedKillerID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.SimulatedScene.simulatedVictimID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.SimulatedScene.startAnimations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.SimulatedScene.updateParticlesTimeScale

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes.SimulatedScene.updateVehicleEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.SimulatedScene.vehicleLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.SimulationAvailability

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AVAILABLE", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END_OF_BATTLE", 
    "NOT_AVAILABLE_MISSING_DATA", 
    "NOT_ENOUGH_TIME", 
    "NOT_KILLED_BY_SHOT", 
    "NOT_SUPPORTED_MODE", 
    "VEHICLES_TOO_CLOSE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.StartCamDirection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AWAY_FROM_TARGET", 
    "TOWARDS_TARGET", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.StartCamDirection._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.kill_cam_modes.StartCamDirection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes.WHEELED_DEATH_DELAY_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wheeledDeathCounter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes._LOOK_AT_KILLER_DURATION_LEGACY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes._LOOK_AT_KILLER_SUBSTITUTE_WAIT_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes._NO_SKIP_DEATH_CAM_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes._PARTICLES_DURATION_AFTER_SHOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_modes._PAUSE_BUTTON_COOLDOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes._PREPARE_KILLER_VISION_FADE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes._RADIUS_ALPHA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes._SHOW_KILLER_VISION_FADE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes._START_VISION_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes._logger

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_modes._readCameraTransitionSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cameraDataSec)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

## Relationships

- AvatarInputHandler.kill_cam_modes.IBattleFieldController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.IBattleFieldController - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleFieldController.getAliveVehicles (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleFieldController - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleFieldController.setVehicleData (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleFieldController - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleFieldController.setVehicleVisible (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleFieldController - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleFieldController.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleFieldController - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleFieldController.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.getPreferredAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.isManualBind (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.updateTargetedEnemiesForGuns (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.isSelfVehicle (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.onSwitchViewpoint (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.setAimingMode (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.getAimingMode (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.create (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.selectPlayer (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.updateTrajectory (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.resetGunMarkers (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.updateShootingStatus (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.selectViewPoint (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.setGunMarkerFlag (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.prerequisites (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.resetAimingMode (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.onMinimapClicked (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.enableSwitchAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.onAutorotationChanged (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.setObservedVehicle (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IControlMode.updateGunMarker (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes - **IMPORTS** -> GUI (Runtime module namespace reference)
- AvatarInputHandler.kill_cam_modes.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.KillModeBase - **INHERITS** -> AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.KillModeBase - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.KillModeBase - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillModeBase.enable (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase - **DECLARES_PROPERTY** -> AvatarInputHandler.kill_cam_modes.KillModeBase._killerIsSpotted (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillModeBase - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillModeBase._tryDecrementWheeledDeathCounter (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillModeBase._isFirstTenDeathsWheeledTank (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillModeBase._changeKillCamModeState (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase - **DECLARES_PROPERTY** -> AvatarInputHandler.kill_cam_modes.KillModeBase.killCamState (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillModeBase - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillModeBase._isKillByShot (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillModeBase._switchToCtrlMode (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillModeBase.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillModeBase.disable (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillModeBase._checkSimulationAvailability (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillModeBase._canSkipKillCamera (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase - **DECLARES_PROPERTY** -> AvatarInputHandler.kill_cam_modes.KillModeBase.killCamCtrl (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillModeBase - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillModeBase._leaveMode (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillModeBase._canSwitchToFreecam (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillModeBase._canShowKillerVisionInPeriod (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillModeBase._KillModeBase__onReceiveKillerID (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillModeBase.create (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillModeBase._validateRawSimulationData (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase - **DECLARES_PROPERTY** -> AvatarInputHandler.kill_cam_modes.KillModeBase.camera (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillModeBase - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillModeBase._canSwitchToAllyVehicle (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillModeBase._handleModeExecution (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillModeBase.destroy (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillModeBase._KillModeBase__getRawSimulationData (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase - **DECLARES_PROPERTY** -> AvatarInputHandler.kill_cam_modes.KillModeBase.curVehicleID (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillModeBase - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillModeBase._areBothTeamsAlive (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulationAvailability - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **INHERITS** -> AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **INHERITS** -> helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.setPivotSettings (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__calcAimOffset (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__isSettingsEnabled (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__updateAdvancedCollision (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.isCamInTransition (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__calcCurOscillatorAcceleration (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._setDynamicCollisions (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.create (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__setCameraAimPoint (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.enableDynamicCamera (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.camera (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__startInputInertiaTransition (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._createCamera (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.isCameraDynamic (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__setVehicleMProv (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.enable (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.getReasonsAffectCameraDirectly (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.shiftCamPos (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.reinitMatrix (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.applyDistantImpulse (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__updateOscillators (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__updateLodBiasForTanks (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.angles (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__hideCommanderCamHint (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.setCameraDistance (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__setCameraPosition (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__applyNoiseImpulse (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__getAbsoluteDistRange (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__calcFocalPoint (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.reload (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__updateCollideAnimator (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__calcRelativeDist (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._getFovRatio (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__adjustMinDistForShotPointCalc (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__checkNewDistance (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.restartCameraTransition (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__calcAimMatrix (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.writeUserPreferences (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._updateProperties (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.getPivotSettings (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.inputInertiaTeleport (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.setToVehicleDirection (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.update (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.getCameraDistance (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.cloneState (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__keepCameraOrientation (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__setupCameraTransition (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.setYawPitch (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__setupCameraProviders (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__calculateInputInertiaMinMax (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__compareCurrStateSettingsKey (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__setCamera (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__update (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._updateCameraSettings (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._cameraUpdate (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__changeZoomState (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._makeCfg (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__getVehicleMProv (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.disable (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.vehicleMProv (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.isInArcadeZoomState (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.getTargetMProv (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__updateAngles (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.kill_cam_modes.ArcadeCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes - **IMPORTS** -> Math (Runtime module namespace reference)
- AvatarInputHandler.kill_cam_modes.DeathCamEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.DeathCamEvent - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.DeathCamEvent.EventType (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.DeathCamEvent - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.DeathCamEvent.State (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes - **IMPORTS** -> helpers.uniprof (Runtime module namespace reference)
- AvatarInputHandler.kill_cam_modes - **IMPORTS** -> Keys (Runtime module namespace reference)
- AvatarInputHandler.kill_cam_modes.StartCamDirection - **INHERITS** -> enum.Enum (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.StartCamDirection - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.StartCamDirection._member_type_ (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene.disableScene (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__pauseSequences (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__isVehicleAnimationInProgress (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene.vehicleLoaded (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__showGameplayEntities (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene.create (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene._PostEffectsManager (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__getTurretAndGunLimits (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__hideGameplayEntities (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_PROPERTY** -> AvatarInputHandler.kill_cam_modes.SimulatedScene.simulatedKillerID (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene.pauseOrResumeAnimations (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene.hideEdgeEffects (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene.destroy (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_PROPERTY** -> AvatarInputHandler.kill_cam_modes.SimulatedScene.simulatedVictimID (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene.getMovementData (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__getMechanicsInfo (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__isAttackerSPG (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene.updateVehicleEntities (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene.displayEffects (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__truncateMovementData (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene.setPendingShotID (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene.enableScene (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene.saveKillSnapshot (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__createSimulatedVehicles (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__onSimulatedSceneEnded (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene.startAnimations (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene.updateParticlesTimeScale (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__prepareAnimations (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__simulatedVehiclesAppearanceReady (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__onAnimatorFinished (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__pauseParticlesAndEffects (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__createSimulatedVehicle (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- AvatarInputHandler.kill_cam_modes - **IMPORTS** -> typing (Runtime module namespace reference)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ATTACK_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.ATTACK_REASON - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ATTACK_REASON.getIndex (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ATTACK_REASON - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.ATTACK_REASON.getValue (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- AvatarInputHandler.kill_cam_modes - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- AvatarInputHandler.kill_cam_modes - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__showChoiceWindow (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__fadeScreen (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.PostmortemDelay.stop (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.PostmortemDelay.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__cancelWait (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.PostmortemDelay.destroy (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__onVehicleLeaveWorld (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__onContinueBattle (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__setCameraSettings (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__startKillerVision (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__moveCameraTo (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__onRoundFinished (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.PostmortemDelay.start (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__tryStartKillerVision (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__onKillerVisionFinished (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.CallbackDelayer.delayCallback (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.CallbackDelayer.destroy (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.CallbackDelayer.stopCallback (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **INHERITS** -> AvatarInputHandler.kill_cam_modes.KillModeBase (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode.handleReplayKeyEvent (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__fadeScreen (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._switchToCtrlMode (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__startScreenFade (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode.isSelfVehicle (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__prepareAnimationsAndCam (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__forceExitKillCamScene (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__simulatedSceneEnded (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._leaveMode (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__notifyKillCamCtrl (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode.create (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._validateRawSimulationData (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__onArenaPeriodChanged (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_PROPERTY** -> AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__isRicochet (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode.destroy (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__stopParticlesAfterShot (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._handleModeExecution (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode.enable (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__startBlackScreen (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__displayKillCamAnimationEffects (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._checkSimulationAvailability (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__initializeSimulationData (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__fadeAndPrepareKillCamData (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode.disable (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__skipKillCam (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__onVehicleAnimationFinished (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._canSkipKillCamera (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__onVehicleRespawn (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__enableEdgeDrawing (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__startKillCamSimulation (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__onRespawnInfoUpdate (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__onAllVehiclesLoaded (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__fadeAndLeaveKillCam (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode.togglePauseKillCam (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__setBlackScreen (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__onSwitchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__isDistanceFarEnough (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__pauseResumeChanged (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.getNotifications (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.getFilterDefault (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.setManualData (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.getNotificationDefault (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.setUIFlag (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.getFilterDefaults (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings._getValue (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.completeVersionedRules (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.setCounters (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.getFavorites (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.clearCache (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.getCounters (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.setNotifications (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings._readSection (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.getNewbieHints (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.setNewbieHints (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings._readUserSection (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.isCleanPC (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.getBattleHints (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.getUIFlag (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.getFilter (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.setSettings (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.rebindKey (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.convert (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.getSettings (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.setFavorites (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.getSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.setBattleHints (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.setFilter (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.getManualData (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings._setValue (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.onSettingsChanging (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.clearVersionedRules (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.AccountSettings.setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes - **IMPORTS** -> constants (Runtime module namespace reference)
- AvatarInputHandler.kill_cam_modes - **IMPORTS** -> logging (Runtime module namespace reference)
- AvatarInputHandler.kill_cam_modes.POSTMORTEM_MODIFIERS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes - **IMPORTS** -> math_utils (Runtime module namespace reference)
- AvatarInputHandler.kill_cam_modes.KillCamera - **INHERITS** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__moveCameraTo (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.kill_cam_modes.KillCamera.hasNonPiercedDamage (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__startPhaseTwoUnspotted (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__getCameraLength (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__shouldHideBushes (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__transitionToSpottedPhaseTwo (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera.setCameraToLookTowards (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.kill_cam_modes.KillCamera.projectileTriNorm (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__setKillCamDistance (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__setCursorCollision (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.kill_cam_modes.KillCamera.playerHuskID (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__setCurrentState (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__transitionToUnspottedPhaseThree (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__pauseMove (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._updateProperties (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__startPhaseOneUnspotted (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__setupCameraYawPitchBeforeSpin (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera.startKillerVision (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.kill_cam_modes.KillCamera.hasProjectilePierced (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__startPhaseThreeUnspotted (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__getPointAboveWater (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__transitionToSpottedFinish (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera.enable (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__startPhaseTwoSpotted (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.kill_cam_modes.KillCamera.trajectoryPoints (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.kill_cam_modes.KillCamera.delayMgr (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__prepareMatrixWithTrajectoryPoints (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._createCamera (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera.isCameraRotationInverted (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera.update (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.kill_cam_modes.KillCamera.isSPG (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__startPhaseOneSpotted (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__getPointBeforeCollision (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera.calculateProperTravelTime (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.kill_cam_modes.KillCamera.currentState (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera.userInterruption (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__enableTreeHiding (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__onKillerVisionFinished (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__transitionToSpottedPhaseThree (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera.stopActiveVision (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._updateCameraSettings (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__collisionLoop (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__resumeMove (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.kill_cam_modes.KillCamera.isNonPenetratingExplosion (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera.calculatePhaseDurations (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__startPhaseThreeSpotted (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__setCameraSettings (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera.disable (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__transitionToUnspottedPhaseTwo (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__startTransitionPhase (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__adjustCameraDistance (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__transitionToUnspottedFinish (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera.setCollisionsOnlyAtPos (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera.resetCamera (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__updateCameraSettingsOnPause (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera.startPlayerVision (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.KillCamera.setTestData (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes - **IMPORTS** -> weakref (Runtime module namespace reference)
- AvatarInputHandler.kill_cam_modes - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.kill_cam_modes.LookAtKillerMode - **INHERITS** -> AvatarInputHandler.kill_cam_modes.KillModeBase (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.LookAtKillerMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.LookAtKillerMode._handleModeExecution (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.LookAtKillerMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.LookAtKillerMode._leaveMode (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.LookAtKillerMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.LookAtKillerMode._LookAtKillerMode__handleLookAtKillerFlow (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.LookAtKillerMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.LookAtKillerMode._LookAtKillerMode__startCameraRotation (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.LookAtKillerMode - **DECLARES_METHOD** -> AvatarInputHandler.kill_cam_modes.LookAtKillerMode._LookAtKillerMode__handleCameraRotation (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)