# cgf_components.stats_display_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components.stats_display_components
- **Objects:** 137
- **Updated:** 2026-12-02 10:57:55

## Objects

### cgf_components.stats_display_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/stats_display_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "AnimatorComponent", 
    "BONUS_CAPS", 
    "BigWorld", 
    "CGF", 
    "ComponentProperty", 
    "DecalComponent", 
    "DelayDisplayUpdater", 
    "IBattleSessionProvider", 
    "IHangarSpace", 
    "MAGNITUDE_SYMBOL_LIST", 
    "OVERFLOW_SYMBOL", 
    "StatTrackerStatistic", 
    "StatisticDisplayComponent", 
    "TrackedStatisticComponentSystem", 
    "_isAvatarReady", 
    "_logger", 
    "absolute_import", 
    "adjustToAllowedStatTrackerNumber", 
    "dependency", 
    "displaySymbolsIterator", 
    "division", 
    "findParentVehicle", 
    "g_playerEvents", 
    "getStatTrackersVehicleStats", 
    "isPlayerAccount", 
    "isPlayerAvatar", 
    "isPlayerExist", 
    "logging", 
    "math", 
    "numberStatsFormatter", 
    "registerComponent", 
    "roundDown", 
    "typing", 
    "vehicleKillsStatsGetter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.stats_display_components.AnimatorComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "addEventReaction", 
    "getDuration", 
    "getDurationByName", 
    "getStateNodeName", 
    "isPlaying", 
    "isPlayingByName", 
    "removeEventReaction", 
    "reset", 
    "setBoolParam", 
    "setFloatParam", 
    "setIntParam", 
    "setTrigger", 
    "start", 
    "startLayer", 
    "startLayerByIndex", 
    "startLayerByName", 
    "startTime", 
    "stop", 
    "stopLayer", 
    "stopLayerByIndex", 
    "stopLayerByName"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.AnimatorComponent.addEventReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addEventReaction(self: GenericComponents.AnimatorComponent, arg0: BW::ScriptObject) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent"
}

**Additional Topics:** Animation, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.stats_display_components.AnimatorComponent.getDuration

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getDuration(self: GenericComponents.AnimatorComponent, index: int = 0) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.AnimatorComponent.getDurationByName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getDurationByName(self: GenericComponents.AnimatorComponent, arg0: unicode) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Localization and Text

### cgf_components.stats_display_components.AnimatorComponent.getStateNodeName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getStateNodeName(self: GenericComponents.AnimatorComponent, arg0: int) -> unicode

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Localization and Text

### cgf_components.stats_display_components.AnimatorComponent.isPlaying

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isPlaying(self: GenericComponents.AnimatorComponent) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.AnimatorComponent.isPlayingByName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isPlayingByName(self: GenericComponents.AnimatorComponent, arg0: unicode) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Localization and Text

### cgf_components.stats_display_components.AnimatorComponent.removeEventReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removeEventReaction(self: GenericComponents.AnimatorComponent, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent"
}

**Additional Topics:** Animation, Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.stats_display_components.AnimatorComponent.reset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

reset(self: GenericComponents.AnimatorComponent, time: float = 0.0) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.AnimatorComponent.setBoolParam

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setBoolParam(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: bool, layer: int = 18446744073709551615L) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Localization and Text

### cgf_components.stats_display_components.AnimatorComponent.setFloatParam

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setFloatParam(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: float, layer: int = 18446744073709551615L) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Localization and Text

### cgf_components.stats_display_components.AnimatorComponent.setIntParam

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setIntParam(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: int, layer: int = 18446744073709551615L) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Localization and Text

### cgf_components.stats_display_components.AnimatorComponent.setTrigger

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setTrigger(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: bool = True, layer: int = 18446744073709551615L) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Localization and Text

### cgf_components.stats_display_components.AnimatorComponent.start

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

start(self: GenericComponents.AnimatorComponent, startTime: float = 0.0) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.AnimatorComponent.startLayer

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

startLayer(self: GenericComponents.AnimatorComponent, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.AnimatorComponent.startLayerByIndex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

startLayerByIndex(self: GenericComponents.AnimatorComponent, index: int, time: float = 0.0) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.AnimatorComponent.startLayerByName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

startLayerByName(self: GenericComponents.AnimatorComponent, name: unicode, time: float = 0.0) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Localization and Text

### cgf_components.stats_display_components.AnimatorComponent.startTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.AnimatorComponent.stop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

stop(self: GenericComponents.AnimatorComponent) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.AnimatorComponent.stopLayer

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

stopLayer(self: GenericComponents.AnimatorComponent, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.AnimatorComponent.stopLayerByIndex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

stopLayerByIndex(self: GenericComponents.AnimatorComponent, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.AnimatorComponent.stopLayerByName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

stopLayerByName(self: GenericComponents.AnimatorComponent, arg0: unicode) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.AnimatorComponent"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface, Localization and Text

### cgf_components.stats_display_components.BONUS_CAPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 195, 
  "attribute_names": [
    "ACHIEVEMENT_CONDITIONS_EXT", 
    "ADDITIONAL_XP_POSTBATTLE", 
    "AFL_ENABLED", 
    "AI_ONLY_VICTORY", 
    "ALLY_STUN_PENALTY", 
    "ALLY_STUN_TEAM_KILL", 
    "ALLY_TEAM_KILL", 
    "ALL_TRACERS_VISIBLE", 
    "ANONYMIZER", 
    "ANONYMIZER_ENEMY_TEAM", 
    "ARENA_COMMANDS", 
    "ARENA_INFO", 
    "AUTOSHOOT_RELAXATION", 
    "AVATAR_QUESTS", 
    "BALANCE_BATTLE_MODIFIERS", 
    "BATTLEROYALE", 
    "BATTLE_NOTIFIER", 
    "BECOME_AN_OBSERVER_AFTER_DEATH", 
    "BOOSTERS", 
    "CLAN_BOOSTERS", 
    "COMMENDATIONS_LIVE_TAGS", 
    "COMMENDATIONS_MESSAGES", 
    "COMMON_CHAT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CONE_VISIBILITY", 
    "CREDITS", 
    "CREW_IMMUNE_TO_DAMAGE", 
    "CREW_XP", 
    "CUSTOMIZATION_PROGRESSION", 
    "CUSTOM_ALLY_DAMAGE_EFFECT", 
    "CYBERSPORT_RATING", 
    "DAILY_MULTIPLIED_XP", 
    "DAILY_QUESTS", 
    "DAMAGE_VEHICLE", 
    "DEATHZONES", 
    "DEATH_ZONES", 
    "DESTRUCTIBLE_ENTITIES", 
    "DETAILED_XP", 
    "DISABLE_ARENA_REUSE", 
    "DISABLE_ARTY_AIMING_MODE", 
    "DISABLE_AUTO_AIM", 
    "DISABLE_DEFAULT_SIXTH_SENSE", 
    "DISABLE_SNIPER_AIMING_MODE", 
    "DISABLE_TURRET_DETACH", 
    "DISABLE_VISUAL_SCRIPT", 
    "DOG_TAG", 
    "DONT_SHOW_BATTLE_RESULTS_IMMEDIATELY", 
    "DOSSIER_15X15", 
    "DOSSIER_30X30", 
    "DOSSIER_7X7", 
    "DOSSIER_ACHIEVEMENTS", 
    "DOSSIER_ACHIEVEMENTS_15X15", 
    "DOSSIER_ACHIEVEMENTS_7X7", 
    "DOSSIER_ACHIEVEMENTS_EPIC_BATTLE", 
    "DOSSIER_ACHIEVEMENTS_FALLOUT", 
    "DOSSIER_ACHIEVEMENTS_RANKED15X15", 
    "DOSSIER_ACHIEVEMENTS_RATED7X7", 
    "DOSSIER_ACHIEVEMENTS_SORTIE", 
    "DOSSIER_CLAN", 
    "DOSSIER_EPIC_BATTLE", 
    "DOSSIER_FALLOUT", 
    "DOSSIER_FORT_BATTLE", 
    "DOSSIER_GLOBAL_MAP", 
    "DOSSIER_KILL_LIST", 
    "DOSSIER_MARKS_ON_GUN", 
    "DOSSIER_MARK_OF_MASTERY", 
    "DOSSIER_MAX15X15", 
    "DOSSIER_MAX30X30", 
    "DOSSIER_MAX7X7", 
    "DOSSIER_MAXFALLOUT", 
    "DOSSIER_MAXFORTBATTLE", 
    "DOSSIER_MAXRANKED", 
    "DOSSIER_MAXRATED7X7", 
    "DOSSIER_MAXSORTIE", 
    "DOSSIER_MAX_EPIC_BATTLE", 
    "DOSSIER_RANKED", 
    "DOSSIER_RATED7X7", 
    "DOSSIER_SORTIE", 
    "DOSSIER_TOTAL", 
    "DYN_SQUADS", 
    "EPIC", 
    "EVENT_BOOSTERS", 
    "EXTENDED_SPG_MECHANICS", 
    "EXTERNAL_WINNER_PROCESSOR", 
    "FAIRPLAY", 
    "FLAG_MECHANICS", 
    "FOLLOW_WINNER", 
    "FORCE_AI", 
    "FORCE_DROWN", 
    "FORT_BATTLE", 
    "FREE_AMMO", 
    "FREE_BATTLE_RESOURCES", 
    "FREE_XP", 
    "GRINCH", 
    "HEALTH_BROADCAST", 
    "HIGHLIGHT_BOTS_AS_PLAYERS_IN_BC", 
    "HOLIDAY_OPS_BONUSES", 
    "INFINITE_AMMO", 
    "INTERACTIVE_STATS", 
    "IN_BATTLE_UPGRADES", 
    "IN_BATTLE_XP", 
    "LASER_SIGHT", 
    "LAST_STAND", 
    "LIFT_OVER", 
    "LOG_ALL_VEHICLES", 
    "LOOT", 
    "LOOT_DROP", 
    "MAPBOX", 
    "MATCHMAKER_STATS", 
    "META", 
    "MULTITEAMS", 
    "NOVICE_STATS", 
    "NO_ALLY_DAMAGE", 
    "NO_ART_PREPARATION", 
    "NO_EMPTY_VITAL_HISTORY", 
    "NO_PREBATTLE_MARKERS", 
    "NO_PREFAB_EFFECTS", 
    "NO_RECONNECT", 
    "NO_REMOVE_RENTED_STYLE", 
    "OBSERVER_INFO", 
    "OBSERVER_SEES_ALL", 
    "OVERRIDE_BONUS_CAPS", 
    "OVERTIME_MECHANIC", 
    "PET_SYSTEM_BONUSES", 
    "PIGGY_BANK_CREDITS", 
    "PIGGY_BANK_FREE_XP", 
    "PLAYER_RANK_MECHANICS", 
    "PLAYER_SATISFACTION_RATING", 
    "POINTS_OF_INTEREST", 
    "PREM_CREDITS", 
    "PREM_DYN_CURRENCIES", 
    "PREM_QUESTS", 
    "PREM_SQUAD_CREDITS", 
    "PREM_TMEN_XP", 
    "PREM_VEHICLE", 
    "PREM_XP", 
    "PRESTIGE_SYSTEM", 
    "PRESTIGE_SYSTEM_HUD", 
    "PRE_BATTLE_HIGHLIGHTS", 
    "PROTECTION_ZONE", 
    "QUESTS", 
    "RADAR", 
    "RAGE_MECHANICS", 
    "RANKED", 
    "RANSOM_IN", 
    "RANSOM_OUT", 
    "RECOVERY_MECHANIC", 
    "REFSYSTEM_20_BONUS", 
    "REF_SYSTEM_BONUS", 
    "RENT_BATTLES_COUNTED", 
    "REPAIR_MECHANICS", 
    "RESOURCE_POINTS", 
    "RESPAWN", 
    "RESULTS", 
    "REWARD_FOR_ACHIEVEMENT", 
    "RIGGED_BATTLE_PENALTY", 
    "ROLE_SYSTEM", 
    "RTS_COMPONENT", 
    "SAFE_TO_LEAVE", 
    "SECTOR_MECHANICS", 
    "SERVER_REPLAY", 
    "SPAM_PROTECTION", 
    "SPAWN_KEY_POINTS", 
    "SQUADS", 
    "SQUAD_MULTITEAMS", 
    "SQUAD_XP", 
    "STAT_TRACKERS_STATS", 
    "STEP_REPAIR_MECHANIC", 
    "SUPPORT_AI", 
    "SWITCH_SETUPS", 
    "TEAM_HEALTH_BAR", 
    "TKILL_RATING", 
    "TRIGGERS", 
    "VEHICLES_AREA_MARKER", 
    "VEHICLES_SPAWN_LIST_STORAGE", 
    "VEHICLE_IN_BATTLE_SELECTION", 
    "VEHICLE_NO_DAMAGE_FROM_STATICS", 
    "VEHICLE_REMOVAL", 
    "VICTORY_DEFEAT_MESSAGE", 
    "VISION_OVERRIDE", 
    "VPP_MODIFICATIONS", 
    "W2GT", 
    "WIN_POINTS_MECHANICS", 
    "WOT_PLUS_PRO_BOOST", 
    "XP", 
    "_ARENA_BONUS_TYPE_CAPS__RULES", 
    "_typeToCaps", 
    "check", 
    "checkAll", 
    "checkAny", 
    "get", 
    "init"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.stats_display_components.BONUS_CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.BONUS_CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.stats_display_components.BONUS_CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.BONUS_CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.stats_display_components.BONUS_CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.BONUS_CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.stats_display_components.BONUS_CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.BONUS_CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.stats_display_components.BONUS_CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.BONUS_CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.stats_display_components.ComponentProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.stats_display_components.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.stats_display_components.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.stats_display_components.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.stats_display_components.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.stats_display_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.stats_display_components.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.stats_display_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.stats_display_components.DecalComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getStickerCount", 
    "partHandle", 
    "receiver", 
    "receiverId", 
    "setCounterStickerValue"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.DecalComponent.getStickerCount

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getStickerCount(self: GenericComponents.DecalComponent) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.DecalComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Timers and Scheduling

### cgf_components.stats_display_components.DecalComponent.partHandle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.DecalComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.DecalComponent.receiver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.DecalComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.DecalComponent.receiverId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.stats_display_components.DecalComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.DecalComponent.setCounterStickerValue

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setCounterStickerValue(self: GenericComponents.DecalComponent, arg0: int, arg1: unicode) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.DecalComponent"
}

**Additional Topics:** Statistics and Analytics, Vehicle Customization, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.DelayDisplayUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### cgf_components.stats_display_components.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### cgf_components.stats_display_components.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### cgf_components.stats_display_components.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### cgf_components.stats_display_components.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### cgf_components.stats_display_components.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### cgf_components.stats_display_components.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### cgf_components.stats_display_components.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### cgf_components.stats_display_components.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### cgf_components.stats_display_components.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### cgf_components.stats_display_components.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### cgf_components.stats_display_components.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### cgf_components.stats_display_components.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### cgf_components.stats_display_components.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### cgf_components.stats_display_components.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.IHangarSpace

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.stats_display_components.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.stats_display_components.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.stats_display_components.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.stats_display_components.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

### cgf_components.stats_display_components.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

### cgf_components.stats_display_components.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.stats_display_components.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.stats_display_components.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.stats_display_components.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.stats_display_components.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### cgf_components.stats_display_components.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.stats_display_components.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### cgf_components.stats_display_components.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### cgf_components.stats_display_components.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.stats_display_components.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### cgf_components.stats_display_components.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### cgf_components.stats_display_components.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.stats_display_components.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.stats_display_components.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.stats_display_components.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.stats_display_components.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.stats_display_components.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### cgf_components.stats_display_components.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### cgf_components.stats_display_components.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### cgf_components.stats_display_components.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.stats_display_components.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### cgf_components.stats_display_components.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### cgf_components.stats_display_components.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.stats_display_components.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### cgf_components.stats_display_components.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.stats_display_components.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.stats_display_components.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.stats_display_components.OVERFLOW_SYMBOL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

!

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.stats_display_components.StatTrackerStatistic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "KILLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.stats_display_components.StatisticDisplayComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "delayList", 
    "domain", 
    "editorTitle", 
    "trackedStatistic"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.TrackedStatisticComponentSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AnimatorAccess", 
    "Reactions", 
    "StatisticActivated", 
    "StatisticsIterate", 
    "StatisticsUpdateIterate", 
    "_TrackedStatisticComponentSystem__availableStats", 
    "_TrackedStatisticComponentSystem__hangarSpace", 
    "_TrackedStatisticComponentSystem__hangarUpdate", 
    "_TrackedStatisticComponentSystem__inBattleUpdate", 
    "_TrackedStatisticComponentSystem__onAvatarReady", 
    "_TrackedStatisticComponentSystem__onDossierResync", 
    "_TrackedStatisticComponentSystem__onVehicleStatisticsUpdate", 
    "_TrackedStatisticComponentSystem__sessionProvider", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "update", 
    "updateCounterValue"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.stats_display_components.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__hangarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statisticDisplay, vehicle, decalComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.TrackedStatisticComponentSystem"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Hangar and Garage

### cgf_components.stats_display_components.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__inBattleUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.TrackedStatisticComponentSystem"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.TrackedStatisticComponentSystem"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.stats_display_components.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__onDossierResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.TrackedStatisticComponentSystem"
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication, Equipment and Consumables, User Interface

### cgf_components.stats_display_components.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__onVehicleStatisticsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.TrackedStatisticComponentSystem"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.stats_display_components.TrackedStatisticComponentSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.TrackedStatisticComponentSystem"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.stats_display_components.TrackedStatisticComponentSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.TrackedStatisticComponentSystem"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.stats_display_components.TrackedStatisticComponentSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.TrackedStatisticComponentSystem"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.stats_display_components.TrackedStatisticComponentSystem.updateCounterValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.stats_display_components.TrackedStatisticComponentSystem"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.stats_display_components._isAvatarReady

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.stats_display_components._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### cgf_components.stats_display_components.adjustToAllowedStatTrackerNumber

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.stats_display_components.displaySymbolsIterator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (formattedNum)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.stats_display_components.findParentVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gameObject)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.stats_display_components.g_playerEvents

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.stats_display_components.getStatTrackersVehicleStats

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.stats_display_components.isPlayerAccount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.stats_display_components.isPlayerAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.stats_display_components.isPlayerExist

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.stats_display_components.numberStatsFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, digitLimit)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.stats_display_components.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.stats_display_components.roundDown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, digitAfterDecimal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.stats_display_components.vehicleKillsStatsGetter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, arenaDP)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- cgf_components.stats_display_components.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.stats_display_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.stats_display_components.ComponentProperty.index (Runtime property descriptor)
- cgf_components.stats_display_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.stats_display_components.ComponentProperty.name (Runtime property descriptor)
- cgf_components.stats_display_components.ComponentProperty - **DECLARES_METHOD** -> cgf_components.stats_display_components.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.stats_display_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.stats_display_components.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.stats_display_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.stats_display_components.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.stats_display_components.BONUS_CAPS - **DECLARES_METHOD** -> cgf_components.stats_display_components.BONUS_CAPS.init (Runtime class dictionary)
- cgf_components.stats_display_components.BONUS_CAPS - **DECLARES_METHOD** -> cgf_components.stats_display_components.BONUS_CAPS.checkAny (Runtime class dictionary)
- cgf_components.stats_display_components.BONUS_CAPS - **DECLARES_METHOD** -> cgf_components.stats_display_components.BONUS_CAPS.get (Runtime class dictionary)
- cgf_components.stats_display_components.BONUS_CAPS - **DECLARES_METHOD** -> cgf_components.stats_display_components.BONUS_CAPS.check (Runtime class dictionary)
- cgf_components.stats_display_components.BONUS_CAPS - **DECLARES_METHOD** -> cgf_components.stats_display_components.BONUS_CAPS.checkAll (Runtime class dictionary)
- cgf_components.stats_display_components - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- cgf_components.stats_display_components - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- cgf_components.stats_display_components.TrackedStatisticComponentSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.stats_display_components.TrackedStatisticComponentSystem - **DECLARES_METHOD** -> cgf_components.stats_display_components.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__onVehicleStatisticsUpdate (Runtime class dictionary)
- cgf_components.stats_display_components.TrackedStatisticComponentSystem - **DECLARES_METHOD** -> cgf_components.stats_display_components.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__inBattleUpdate (Runtime class dictionary)
- cgf_components.stats_display_components.TrackedStatisticComponentSystem - **DECLARES_METHOD** -> cgf_components.stats_display_components.TrackedStatisticComponentSystem.update (Runtime class dictionary)
- cgf_components.stats_display_components.TrackedStatisticComponentSystem - **DECLARES_METHOD** -> cgf_components.stats_display_components.TrackedStatisticComponentSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.stats_display_components.TrackedStatisticComponentSystem - **DECLARES_METHOD** -> cgf_components.stats_display_components.TrackedStatisticComponentSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.stats_display_components.TrackedStatisticComponentSystem - **DECLARES_METHOD** -> cgf_components.stats_display_components.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__onDossierResync (Runtime class dictionary)
- cgf_components.stats_display_components.TrackedStatisticComponentSystem - **DECLARES_METHOD** -> cgf_components.stats_display_components.TrackedStatisticComponentSystem.updateCounterValue (Runtime class dictionary)
- cgf_components.stats_display_components.TrackedStatisticComponentSystem - **DECLARES_METHOD** -> cgf_components.stats_display_components.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__onAvatarReady (Runtime class dictionary)
- cgf_components.stats_display_components.TrackedStatisticComponentSystem - **DECLARES_METHOD** -> cgf_components.stats_display_components.TrackedStatisticComponentSystem._TrackedStatisticComponentSystem__hangarUpdate (Runtime class dictionary)
- cgf_components.stats_display_components.DelayDisplayUpdater - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.stats_display_components - **IMPORTS** -> math (Runtime module namespace reference)
- cgf_components.stats_display_components.StatTrackerStatistic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.stats_display_components.AnimatorComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.stats_display_components.AnimatorComponent - **DECLARES_METHOD** -> cgf_components.stats_display_components.AnimatorComponent.reset (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent - **DECLARES_METHOD** -> cgf_components.stats_display_components.AnimatorComponent.setIntParam (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent - **DECLARES_PROPERTY** -> cgf_components.stats_display_components.AnimatorComponent.startTime (Runtime property descriptor)
- cgf_components.stats_display_components.AnimatorComponent - **DECLARES_METHOD** -> cgf_components.stats_display_components.AnimatorComponent.getStateNodeName (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent - **DECLARES_METHOD** -> cgf_components.stats_display_components.AnimatorComponent.setBoolParam (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent - **DECLARES_METHOD** -> cgf_components.stats_display_components.AnimatorComponent.startLayer (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent - **DECLARES_METHOD** -> cgf_components.stats_display_components.AnimatorComponent.isPlayingByName (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent - **DECLARES_METHOD** -> cgf_components.stats_display_components.AnimatorComponent.stop (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent - **DECLARES_METHOD** -> cgf_components.stats_display_components.AnimatorComponent.startLayerByIndex (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent - **DECLARES_METHOD** -> cgf_components.stats_display_components.AnimatorComponent.start (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent - **DECLARES_METHOD** -> cgf_components.stats_display_components.AnimatorComponent.addEventReaction (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent - **DECLARES_METHOD** -> cgf_components.stats_display_components.AnimatorComponent.startLayerByName (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent - **DECLARES_METHOD** -> cgf_components.stats_display_components.AnimatorComponent.setFloatParam (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent - **DECLARES_METHOD** -> cgf_components.stats_display_components.AnimatorComponent.setTrigger (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent - **DECLARES_METHOD** -> cgf_components.stats_display_components.AnimatorComponent.stopLayer (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent - **DECLARES_METHOD** -> cgf_components.stats_display_components.AnimatorComponent.getDuration (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent - **DECLARES_METHOD** -> cgf_components.stats_display_components.AnimatorComponent.stopLayerByIndex (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent - **DECLARES_METHOD** -> cgf_components.stats_display_components.AnimatorComponent.removeEventReaction (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent - **DECLARES_METHOD** -> cgf_components.stats_display_components.AnimatorComponent.isPlaying (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent - **DECLARES_METHOD** -> cgf_components.stats_display_components.AnimatorComponent.stopLayerByName (Runtime class dictionary)
- cgf_components.stats_display_components.AnimatorComponent - **DECLARES_METHOD** -> cgf_components.stats_display_components.AnimatorComponent.getDurationByName (Runtime class dictionary)
- cgf_components.stats_display_components - **IMPORTS** -> logging (Runtime module namespace reference)
- cgf_components.stats_display_components - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.stats_display_components - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- cgf_components.stats_display_components - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- cgf_components.stats_display_components.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.stats_display_components.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.stats_display_components.IHangarSpace.getAnchorParams (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.stats_display_components.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.stats_display_components.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.stats_display_components.IHangarSpace.isModelLoaded (Runtime property descriptor)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.stats_display_components.IHangarSpace.removeVehicle (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.stats_display_components.IHangarSpace.visibilityMask (Runtime property descriptor)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.stats_display_components.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.stats_display_components.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.stats_display_components.IHangarSpace.space (Runtime property descriptor)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.stats_display_components.IHangarSpace.init (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.stats_display_components.IHangarSpace.refreshSpace (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.stats_display_components.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.stats_display_components.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.stats_display_components.IHangarSpace.destroy (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.stats_display_components.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.stats_display_components.IHangarSpace.isPremium (Runtime property descriptor)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.stats_display_components.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.stats_display_components.IHangarSpace.spaceInited (Runtime property descriptor)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.stats_display_components.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.stats_display_components.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.stats_display_components.IHangarSpace.spaceID (Runtime property descriptor)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.stats_display_components.IHangarSpace.spacePath (Runtime property descriptor)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.stats_display_components.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.stats_display_components.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.stats_display_components.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.stats_display_components.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.stats_display_components.IHangarSpace.spaceLoading (Runtime class dictionary)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.stats_display_components.IHangarSpace.inited (Runtime property descriptor)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_PROPERTY** -> cgf_components.stats_display_components.IHangarSpace.videoCameraController (Runtime property descriptor)
- cgf_components.stats_display_components.IHangarSpace - **DECLARES_METHOD** -> cgf_components.stats_display_components.IHangarSpace.updateVehicle (Runtime class dictionary)
- cgf_components.stats_display_components - **IMPORTS** -> typing (Runtime module namespace reference)
- cgf_components.stats_display_components.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.stats_display_components.IBattleSessionProvider.dynamic (Runtime property descriptor)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.stats_display_components.IBattleSessionProvider.battleCache (Runtime property descriptor)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.stats_display_components.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.start (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.exit (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.stats_display_components.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.stop (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.stats_display_components.IBattleSessionProvider.shared (Runtime property descriptor)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_PROPERTY** -> cgf_components.stats_display_components.IBattleSessionProvider.invitations (Runtime property descriptor)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.getCtx (Runtime class dictionary)
- cgf_components.stats_display_components.IBattleSessionProvider - **DECLARES_METHOD** -> cgf_components.stats_display_components.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- cgf_components.stats_display_components.StatisticDisplayComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.stats_display_components.DecalComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.stats_display_components.DecalComponent - **DECLARES_METHOD** -> cgf_components.stats_display_components.DecalComponent.getStickerCount (Runtime class dictionary)
- cgf_components.stats_display_components.DecalComponent - **DECLARES_METHOD** -> cgf_components.stats_display_components.DecalComponent.setCounterStickerValue (Runtime class dictionary)
- cgf_components.stats_display_components.DecalComponent - **DECLARES_PROPERTY** -> cgf_components.stats_display_components.DecalComponent.receiver (Runtime property descriptor)
- cgf_components.stats_display_components.DecalComponent - **DECLARES_PROPERTY** -> cgf_components.stats_display_components.DecalComponent.partHandle (Runtime property descriptor)
- cgf_components.stats_display_components.DecalComponent - **DECLARES_PROPERTY** -> cgf_components.stats_display_components.DecalComponent.receiverId (Runtime property descriptor)