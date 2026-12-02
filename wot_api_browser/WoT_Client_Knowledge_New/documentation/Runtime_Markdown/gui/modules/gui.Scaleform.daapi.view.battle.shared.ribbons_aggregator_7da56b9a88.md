# gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator
- **Objects:** 332
- **Updated:** 2026-12-02 11:00:52

## Objects

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 122, 
  "attribute_names": [
    "ATTACK_REASON", 
    "BATTLE_EFFICIENCY_TYPES", 
    "BattleReplay", 
    "DAMAGE_SOURCE", 
    "DAMAGE_SOURCE_TYPES", 
    "Event", 
    "FEEDBACK_EVENT_ID", 
    "IBattleSessionProvider", 
    "ROLE_TYPE", 
    "RibbonsAggregator", 
    "RibbonsAggregatorPlayer", 
    "SequenceIDGenerator", 
    "VEHICLE_VIEW_STATE", 
    "_ACCUMULATED_RIBBON_TYPES", 
    "_AirStrikeDamageRibbon", 
    "_ArtilleryCriticalHitRibbon", 
    "_ArtilleryDamageRibbon", 
    "_ArtilleryFireHitRibbon", 
    "_ArtilleryHitRibbon", 
    "_ArtilleryReceivedDamageHitRibbon", 
    "_ArtilleryReceivedFireHitRibbon", 
    "_AssistRibbonClassFactory", 
    "_BET", 
    "_BaseCaptureBlocked", 
    "_BaseCaptureRibbon", 
    "_BaseDefenceRibbon", 
    "_BasePointsRibbon", 
    "_BattleshipRibbon", 
    "_BlockedDamageRibbon", 
    "_BombersFireHitRibbon", 
    "_BombersHitRibbon", 
    "_BombersReceivedCriticalHitRibbon", 
    "_BombersReceivedDamageHitRibbon", 
    "_BombersReceivedFireHitRibbon", 
    "_CausedDamageRibbon", 
    "_CriticalHitRibbon", 
    "_CriticalRibbonClassFactory", 
    "_DamageRibbonClassFactory", 
    "_DealtDamageByClingBrander", 
    "_DealtDamageByCorrodingShot", 
    "_DealtDamageByFireCircle", 
    "_DealtDamageByThunderStrike", 
    "_DeathZoneRibbon", 
    "_EnemiesStunRibbon", 
    "_EnemyDetectionRibbon", 
    "_EnemyKillRibbon", 
    "_EpicAbilityAssist", 
    "_EpicBaseRibbon", 
    "_EpicDefenderBonus", 
    "_EpicDestructibleDamaged", 
    "_EpicDestructibleDestroyed", 
    "_EpicDestructiblesDefended", 
    "_EpicEnemySectorCapturedRibbon", 
    "_EpicRecoveryRibbon", 
    "_FEEDBACK_EVENTS_TO_IGNORE", 
    "_FEEDBACK_EVENT_TO_RIBBON_CLS_FACTORY", 
    "_FireHitRibbon", 
    "_FortArtilleryHitRibbon", 
    "_FortArtilleryReceivedCriticalHitRibbon", 
    "_FortArtilleryReceivedDamageHitRibbon", 
    "_HERocketDamageRibbon", 
    "_MinefieldDamageRibbon", 
    "_MinefieldZoneRibbon", 
    "_MultiTargetsRibbon", 
    "_MultiVehicleRibbon", 
    "_NOT_CACHED_RIBBON_TYPES", 
    "_PerkRibbon", 
    "_RIBBON_TYPES_AGGREGATED_WITH_KILL_RIBBON", 
    "_RIBBON_TYPES_EXCLUDED_IF_KILL_RIBBON", 
    "_RIBBON_TYPES_EXCLUDED_IN_POSTMORTEM", 
    "_RadioAssistRibbon", 
    "_RamHitRibbon", 
    "_ReceivedBerserkerHitRibbon", 
    "_ReceivedByAirStrikeRibbon", 
    "_ReceivedByArtilleryRibbon", 
    "_ReceivedByClingBranderRibbon", 
    "_ReceivedByDamagingCorrodingShotRibbon", 
    "_ReceivedByDamagingSmokeRibbon", 
    "_ReceivedByDamagingThunderStrikeRibbon", 
    "_ReceivedByFireCircleRibbon", 
    "_ReceivedByHealthAddedRibbon", 
    "_ReceivedByMinefieldRibbon", 
    "_ReceivedBySpawnedBotHitRibbon", 
    "_ReceivedCriticalHitRibbon", 
    "_ReceivedDamageByUnknownSourceRibbon", 
    "_ReceivedDamageHitRibbon", 
    "_ReceivedFireDamageZoneRibbon", 
    "_ReceivedFireHitRibbon", 
    "_ReceivedHERocketDamageRibbon", 
    "_ReceivedRamHitRibbon", 
    "_ReceivedWorldCollisionHitRibbon", 
    "_Ribbon", 
    "_RibbonClassFactory", 
    "_RibbonSingleClassFactory", 
    "_RibbonsCache", 
    "_RoleRibbon", 
    "_SingleVehicleDamageRibbon", 
    "_SingleVehicleReceivedHitRibbon", 
    "_SingleVehicleRibbon", 
    "_SpawnedBotCausedDamageRibbon", 
    "_StaticDeathZoneRibbon", 
    "_StunAssistRibbon", 
    "_TrackAssistRibbon", 
    "_WeatherZoneRibbon", 
    "_WorldCollisionHitRibbon", 
    "_createRibbonFromPlayerFeedbackEvent", 
    "_isRoleBonus", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "createRibbonsAggregator", 
    "defaultdict", 
    "dependency", 
    "logging", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.ATTACK_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ARTILLERY_PROTECTION", 
    "ARTILLERY_SECTOR", 
    "BOMBERS", 
    "DEATH_ZONE", 
    "DROWNING", 
    "FIRE", 
    "OVERTURN", 
    "RAM", 
    "RECOVERY", 
    "SHOT", 
    "WORLD_COLLISION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.BATTLE_EFFICIENCY_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 81, 
  "attribute_names": [
    "ARMOR", 
    "ASSIST", 
    "ASSIST_BY_ABILITY", 
    "ASSIST_SPOT", 
    "ASSIST_STUN", 
    "ASSIST_TRACK", 
    "BASE_CAPTURE_BLOCKED", 
    "BERSERKER", 
    "BURN", 
    "CAPTURE", 
    "COMMANDER_COORDINATION", 
    "COMMANDER_EAGLE_EYE", 
    "COMMANDER_EMERGENCY", 
    "COMMANDER_HOLD_LINE", 
    "COMMANDER_STAY_SHARP", 
    "COMMANDER_TUTOR", 
    "CRITS", 
    "DAMAGE", 
    "DAMAGE_BY_AIRSTRIKE", 
    "DAMAGE_BY_ARTILLERY", 
    "DAMAGE_BY_BATTLESHIP", 
    "DAMAGE_BY_DESTROYER", 
    "DAMAGE_BY_MINEFIELD", 
    "DEALT_DMG_BY_CLING_BRANDER", 
    "DEALT_DMG_BY_CORRODING_SHOT", 
    "DEALT_DMG_BY_FIRE_CIRCLE", 
    "DEALT_DMG_BY_THUNDER_STRIKE", 
    "DEATH_ZONE", 
    "DEFENCE", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "DESTRUCTION", 
    "DETECTION", 
    "DRIVER_BULLETPROOF", 
    "DRIVER_MOTOR_EXPERT", 
    "DRIVER_SUSPENSION_REPAIR", 
    "ENEMY_SECTOR_CAPTURED", 
    "FIRE_DAMAGE_ZONE", 
    "GUNNER_FOCUS", 
    "GUNNER_LONE_WOLF", 
    "HE_ROCKET", 
    "LOADER_DESPERADO", 
    "LOADER_INTUITION", 
    "LOADER_MELEE", 
    "LOADER_SECOND_CHANCE", 
    "MINEFIELD_ZONE", 
    "PERK", 
    "RADIOMAN_EXPERT", 
    "RADIOMAN_SIDE_BY_SIDE", 
    "RADIOMAN_THREAT_SEARCH", 
    "RAM", 
    "RECEIVED_BURN", 
    "RECEIVED_BY_AIRSTRIKE", 
    "RECEIVED_BY_ARTILLERY", 
    "RECEIVED_BY_CLING_BRANDER", 
    "RECEIVED_BY_CORRODING_SHOT", 
    "RECEIVED_BY_DEATH_ZONE", 
    "RECEIVED_BY_FIRE_CIRCLE", 
    "RECEIVED_BY_MINEFIELD", 
    "RECEIVED_BY_SMOKE", 
    "RECEIVED_BY_THUNDER_STRIKE", 
    "RECEIVED_CRITS", 
    "RECEIVED_DAMAGE", 
    "RECEIVED_DMG_BY_SPAWNED_BOT", 
    "RECEIVED_HE_ROCKET", 
    "RECEIVED_RAM", 
    "RECEIVED_WORLD_COLLISION", 
    "SPAWNED_BOT_DMG", 
    "STATIC_DEATH_ZONE", 
    "STUN", 
    "TEAM_DESTRUCTION", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_RECOVERY", 
    "WEATHER_ZONE", 
    "WORLD_COLLISION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.DAMAGE_SOURCE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ARTILLERY", 
    "BOMBERS", 
    "HIDE", 
    "PLAYER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.DAMAGE_SOURCE_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AIRSTRIKE", 
    "ARTILLERY", 
    "AT_SPG", 
    "AT_SPG_ELITE", 
    "BOSS", 
    "BUNKER", 
    "DAMAGE_SOURCES", 
    "FORT_ARTILLERY", 
    "HEAVY_TANK", 
    "HEAVY_TANK_ELITE", 
    "LIGHT_TANK", 
    "LIGHT_TANK_ELITE", 
    "MEDIUM_TANK", 
    "MEDIUM_TANK_ELITE", 
    "SPG", 
    "SPG_ELITE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.FEEDBACK_EVENT_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 88, 
  "attribute_names": [
    "DAMAGE_LOG_SUMMARY", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "ENEMY_DAMAGED_DEVICE_PLAYER", 
    "ENEMY_DAMAGED_HP_PLAYER", 
    "ENEMY_SECTOR_CAPTURED", 
    "ENTITY_IN_FOCUS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_VEHICLE_DAMAGES_DEVICES", 
    "ILLUMINATION_FLARE_SPOTTED_MARKER", 
    "INSPIRE_ASSIST", 
    "LS_GAMEPLAY_ACTION", 
    "LS_NO_HIT", 
    "MINIMAP_MARK_BASE", 
    "MINIMAP_MARK_CELL", 
    "MINIMAP_MARK_OBJECTIVE", 
    "MINIMAP_MARK_POSITION", 
    "MINIMAP_SHOW_MARKER", 
    "PLAYER_ASSIST_TO_KILL_ENEMY", 
    "PLAYER_ASSIST_TO_STUN_ENEMY", 
    "PLAYER_BLOCKED_CAPTURE", 
    "PLAYER_CAPTURED_BASE", 
    "PLAYER_DAMAGED_DEVICE_ENEMY", 
    "PLAYER_DAMAGED_HP_ENEMY", 
    "PLAYER_DROPPED_CAPTURE", 
    "PLAYER_KILLED_ENEMY", 
    "PLAYER_SPOTTED_ENEMY", 
    "PLAYER_STUN_ENEMIES", 
    "PLAYER_USED_ARMOR", 
    "POSTMORTEM_SUMMARY", 
    "SHOW_VEHICLE_DAMAGES_DEVICES", 
    "SMOKE_ASSIST", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "VEHICLE_ACTIVE_GUN_CHANGED", 
    "VEHICLE_AGGRESSIVE_DETECTION", 
    "VEHICLE_ALLY_SUPPORT", 
    "VEHICLE_AOE_HEAL", 
    "VEHICLE_AOE_INSPIRE", 
    "VEHICLE_ARMOR_MISSED", 
    "VEHICLE_ARMOR_PIERCED", 
    "VEHICLE_ARMOR_SCREEN_BLOCKED", 
    "VEHICLE_ATTRS_CHANGED", 
    "VEHICLE_BERSERK", 
    "VEHICLE_CONCENTRATION", 
    "VEHICLE_CRITICAL_HIT", 
    "VEHICLE_CRITICAL_HIT_CHASSIS", 
    "VEHICLE_CRITICAL_HIT_CHASSIS_PIERCED", 
    "VEHICLE_CUSTOM_MARKER", 
    "VEHICLE_DEAD", 
    "VEHICLE_DEBUFF", 
    "VEHICLE_DETECTED", 
    "VEHICLE_FAST_RECHARGE", 
    "VEHICLE_FRONTLINE_REGENERATION_KIT_ACTIVE", 
    "VEHICLE_FRONTLINE_STEALTH_RADAR_ACTIVE", 
    "VEHICLE_HAS_AMMO", 
    "VEHICLE_HEALTH", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_HEAL_POINT", 
    "VEHICLE_HIT", 
    "VEHICLE_HUNTER", 
    "VEHICLE_INSPIRE", 
    "VEHICLE_JUGGERNAUT", 
    "VEHICLE_MARCH", 
    "VEHICLE_PASSIVE_ENGINEERING", 
    "VEHICLE_POINT_RECON", 
    "VEHICLE_RECOVERY_CANCELED", 
    "VEHICLE_RECOVERY_KEY_PRESSED", 
    "VEHICLE_RECOVERY_STATE_UPDATE", 
    "VEHICLE_RED_LINE", 
    "VEHICLE_REPAIR_POINT", 
    "VEHICLE_RICOCHET", 
    "VEHICLE_RISKY_ATTACK_BUFF", 
    "VEHICLE_RISKY_ATTACK_HEAL", 
    "VEHICLE_SHOW_MARKER", 
    "VEHICLE_SHOW_MESSAGE", 
    "VEHICLE_SIGHT_POINTER_SPOTTED", 
    "VEHICLE_SNIPER", 
    "VEHICLE_STUN", 
    "VEHICLE_SURE_SHOT", 
    "VEHICLE_TRACK_BLOCKED", 
    "VEHICLE_VISIBILITY_CHANGED", 
    "VEHICLE_WHEEL_BLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.ROLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ATSPG_ASSAULT", 
    "ATSPG_SNIPER", 
    "ATSPG_SUPPORT", 
    "ATSPG_UNIVERSAL", 
    "HT_ASSAULT", 
    "HT_BREAK", 
    "HT_SUPPORT", 
    "HT_UNIVERSAL", 
    "LT_SCOUT", 
    "LT_SUPPORT", 
    "LT_UNIVERSAL", 
    "MT_ASSAULT", 
    "MT_SNIPER", 
    "MT_SUPPORT", 
    "MT_UNIVERSAL", 
    "NOT_DEFINED", 
    "SPG"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "FEEDBACK_EVENTS_TO_IGNORE", 
    "FEEDBACK_EVENT_TO_RIBBON_CLS_FACTORY", 
    "KILL_RIBBON_BATTLE_EFFICIENCY_TYPE", 
    "RIBBON_TYPES_AGGREGATED_WITH_KILL_RIBBON", 
    "_RibbonsAggregator__filterRibbons", 
    "_RibbonsAggregator__getSortedList", 
    "_RibbonsAggregator__onRespawnBaseMoving", 
    "_aggregateRibbons", 
    "_onPerksChanged", 
    "_onPlayerFeedbackReceived", 
    "_onPostMortemSwitched", 
    "_onVehicleStateUpdated", 
    "clearRibbonsData", 
    "getRibbon", 
    "resetRibbonData", 
    "resume", 
    "sessionProvider", 
    "start", 
    "stop", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__filterRibbons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbons)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__getSortedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbons)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__onRespawnBaseMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._aggregateRibbons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbons)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._onPerksChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, perkData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._onPlayerFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._onPostMortemSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noRespawnPossible, respawnAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator.clearRibbonsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator.getRibbon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator.resetRibbonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator.resume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregatorPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_aggregateRibbons", 
    "_onPlayerFeedbackReceived"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregatorPlayer._aggregateRibbons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbons)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregatorPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregatorPlayer._onPlayerFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregatorPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.VEHICLE_VIEW_STATE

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

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._AirStrikeDamageRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._AirStrikeDamageRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._AirStrikeDamageRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryCriticalHitRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getDamageSource"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedCriticalHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryCriticalHitRibbon.getDamageSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryCriticalHitRibbon"
}

**Additional Topics:** Damage and Destruction

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryDamageRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryDamageRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryDamageRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryFireHitRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryFireHitRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryFireHitRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryHitRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryHitRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryHitRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedDamageHitRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getDamageSource", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedDamageHitRibbon.getDamageSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedDamageHitRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedDamageHitRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedDamageHitRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedFireHitRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getDamageSource"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedFireHitRibbon.getDamageSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedFireHitRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._AssistRibbonClassFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_AssistRibbonClassFactory__radioAssistCls", 
    "_AssistRibbonClassFactory__stunAssistCls", 
    "_AssistRibbonClassFactory__trackAssistCls", 
    "getRibbonClass"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._AssistRibbonClassFactory.getRibbonClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._AssistRibbonClassFactory"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ALL", 
    "BASE_CAPTURE_BLOCKED", 
    "BASE_CAPTURE_DROPPED", 
    "BASE_CAPTURE_POINTS", 
    "CRIT", 
    "CRITS_EVENTS", 
    "DAMAGE", 
    "DAMAGE_EVENTS", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "DETECTED", 
    "DISCLOSED_ATTACK_REASON_IDS", 
    "ENEMY_SECTOR_CAPTURED", 
    "EQUIPMENT_EVENTS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_IF_TARGET_INVISIBLE", 
    "INSPIRE_ASSIST", 
    "KILL", 
    "LS_GAMEPLAY_ACTION", 
    "MULTI_STUN", 
    "POINTS_EVENTS", 
    "RADIO_ASSIST", 
    "RECEIVED_CRIT", 
    "RECEIVED_DAMAGE", 
    "SMOKE_ASSIST", 
    "SPOTTED", 
    "STUN_ASSIST", 
    "STUN_EVENTS", 
    "TANKING", 
    "TARGET_EVENTS", 
    "TARGET_POINTS_EVENTS", 
    "TARGET_VISIBILITY", 
    "TRACK_ASSIST", 
    "VEHICLE_HEALTH_ADDED", 
    "VISIBILITY_EVENTS", 
    "packCrits", 
    "packDamage", 
    "packVisibility", 
    "unpackAttackReason", 
    "unpackCrits", 
    "unpackDamage", 
    "unpackEntityDamage", 
    "unpackVisibility"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.packCrits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.packDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.packVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isVisible, isDirect, isRoleAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.unpackAttackReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.unpackCrits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedCrits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.unpackDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.unpackEntityDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.unpackVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedVisibility)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureBlocked

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureBlocked.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureBlocked"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_canAggregate", 
    "_sessionID", 
    "createFromFeedbackEvent", 
    "getSessionID", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon._canAggregate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon.createFromFeedbackEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ribbonID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon.getSessionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseDefenceRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseDefenceRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseDefenceRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_aggregate", 
    "_points", 
    "createFromFeedbackEvent", 
    "getPoints"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon._aggregate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon.createFromFeedbackEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ribbonID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon.getPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BattleshipRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_aggregate", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BattleshipRibbon._aggregate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BattleshipRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BattleshipRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BattleshipRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BlockedDamageRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BlockedDamageRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BlockedDamageRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersFireHitRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersFireHitRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersFireHitRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersHitRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersHitRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersHitRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedCriticalHitRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getDamageSource"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedCriticalHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedCriticalHitRibbon.getDamageSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedCriticalHitRibbon"
}

**Additional Topics:** Damage and Destruction

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedDamageHitRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getDamageSource", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedDamageHitRibbon.getDamageSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedDamageHitRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedDamageHitRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedDamageHitRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedFireHitRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getDamageSource"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedFireHitRibbon.getDamageSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedFireHitRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CausedDamageRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CausedDamageRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CausedDamageRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalHitRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_extractExtraValue", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalHitRibbon._extractExtraValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalHitRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalHitRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalHitRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalRibbonClassFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRibbonClass"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalRibbonClassFactory.getRibbonClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalRibbonClassFactory"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DamageRibbonClassFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_DamageRibbonClassFactory__artDmgCls", 
    "_DamageRibbonClassFactory__artFireCls", 
    "_DamageRibbonClassFactory__berserker", 
    "_DamageRibbonClassFactory__bombDmgCls", 
    "_DamageRibbonClassFactory__bombFireCls", 
    "_DamageRibbonClassFactory__damageByAirStrike", 
    "_DamageRibbonClassFactory__damageByArtillery", 
    "_DamageRibbonClassFactory__damageByMinefield", 
    "_DamageRibbonClassFactory__damageByThunderStrike", 
    "_DamageRibbonClassFactory__damageCls", 
    "_DamageRibbonClassFactory__damagedByBattleshipCls", 
    "_DamageRibbonClassFactory__damagedByCorrodingShot", 
    "_DamageRibbonClassFactory__damagedByDestroyerCls", 
    "_DamageRibbonClassFactory__damagedByFortArtillery", 
    "_DamageRibbonClassFactory__damagedBySmoke", 
    "_DamageRibbonClassFactory__deathZoneCls", 
    "_DamageRibbonClassFactory__dmgByClingBrander", 
    "_DamageRibbonClassFactory__dmgByFireCircle", 
    "_DamageRibbonClassFactory__fireCls", 
    "_DamageRibbonClassFactory__fireDamageZoneCls", 
    "_DamageRibbonClassFactory__heRocketDamageCls", 
    "_DamageRibbonClassFactory__minefieldZoneCls", 
    "_DamageRibbonClassFactory__ramCls", 
    "_DamageRibbonClassFactory__recoveryCls", 
    "_DamageRibbonClassFactory__spawnedBotDmgCls", 
    "_DamageRibbonClassFactory__staticDeathZoneCls", 
    "_DamageRibbonClassFactory__wcCls", 
    "getRibbonClass"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DamageRibbonClassFactory.getRibbonClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DamageRibbonClassFactory"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByClingBrander

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByClingBrander.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByClingBrander"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByCorrodingShot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByCorrodingShot.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByCorrodingShot"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByFireCircle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByFireCircle.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByFireCircle"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByThunderStrike

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByThunderStrike.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByThunderStrike"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DeathZoneRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_aggregate", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DeathZoneRibbon._aggregate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DeathZoneRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DeathZoneRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DeathZoneRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemiesStunRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_extractTargetsAmount", 
    "createFromFeedbackEvent", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemiesStunRibbon._extractTargetsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, extraValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemiesStunRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemiesStunRibbon.createFromFeedbackEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ribbonID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemiesStunRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemiesStunRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemiesStunRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyDetectionRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_extractExtraValue", 
    "_extractTargetsAmount", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyDetectionRibbon._extractExtraValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyDetectionRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyDetectionRibbon._extractTargetsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyDetectionRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyDetectionRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyDetectionRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_canAggregate", 
    "_extractExtraValue", 
    "createFromFeedbackEvent", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon._canAggregate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon._extractExtraValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon.createFromFeedbackEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ribbonID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicAbilityAssist

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "createFromFeedbackEvent", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicAbilityAssist.createFromFeedbackEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ribbonID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicAbilityAssist"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicAbilityAssist.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicAbilityAssist"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "createFromFeedbackEvent", 
    "getExtraValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon.createFromFeedbackEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ribbonID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon.getExtraValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDefenderBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDefenderBonus.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDefenderBonus"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_aggregate", 
    "_canAggregate", 
    "_damagePoints", 
    "createFromFeedbackEvent", 
    "getExtraValue", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged._aggregate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged._canAggregate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged.createFromFeedbackEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ribbonID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged.getExtraValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDestroyed

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EpicDestructibleDestroyed__extraValue", 
    "createFromFeedbackEvent", 
    "getExtraValue", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDestroyed.createFromFeedbackEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ribbonID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDestroyed"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDestroyed.getExtraValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDestroyed"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDestroyed.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDestroyed"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructiblesDefended

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EpicDestructiblesDefended__extraValue", 
    "createFromFeedbackEvent", 
    "getExtraValue", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructiblesDefended.createFromFeedbackEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ribbonID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructiblesDefended"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructiblesDefended.getExtraValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructiblesDefended"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructiblesDefended.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructiblesDefended"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicEnemySectorCapturedRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicEnemySectorCapturedRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicEnemySectorCapturedRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicRecoveryRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EpicRecoveryRibbon__extraValue", 
    "createFromFeedbackEvent", 
    "getExtraValue", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicRecoveryRibbon.createFromFeedbackEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ribbonID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicRecoveryRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicRecoveryRibbon.getExtraValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicRecoveryRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicRecoveryRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicRecoveryRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FireHitRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FireHitRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FireHitRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryHitRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryHitRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryHitRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryReceivedCriticalHitRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getDamageSource"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedCriticalHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryReceivedCriticalHitRibbon.getDamageSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryReceivedCriticalHitRibbon"
}

**Additional Topics:** Damage and Destruction

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryReceivedDamageHitRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getDamageSource"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryReceivedDamageHitRibbon.getDamageSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryReceivedDamageHitRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._HERocketDamageRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._HERocketDamageRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._HERocketDamageRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldDamageRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldDamageRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldDamageRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldZoneRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_aggregate", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldZoneRibbon._aggregate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldZoneRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldZoneRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldZoneRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_aggregate", 
    "_canAggregate", 
    "_extractExtraValue", 
    "_extractTargetsAmount", 
    "_targetsAmount", 
    "getTargetsAmount"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon._aggregate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon._canAggregate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon._extractExtraValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon._extractTargetsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon.getTargetsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_aggregate", 
    "_canAggregate", 
    "_vehicles", 
    "createFromFeedbackEvent", 
    "getExtraValue", 
    "getTotalExtraValue", 
    "getVehIDs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon._aggregate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon._canAggregate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon.createFromFeedbackEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ribbonID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon.getExtraValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon.getTotalExtraValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon.getVehIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_PerkRibbon__perkID", 
    "_canAggregate", 
    "createFromFeedbackEvent", 
    "getPerkID", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon._canAggregate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon.createFromFeedbackEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ribbonID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon.getPerkID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RadioAssistRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RadioAssistRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RadioAssistRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RamHitRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RamHitRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RamHitRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedBerserkerHitRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedBerserkerHitRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedBerserkerHitRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByAirStrikeRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByAirStrikeRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByAirStrikeRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByArtilleryRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByArtilleryRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByArtilleryRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByClingBranderRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_aggregate", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByClingBranderRibbon._aggregate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByClingBranderRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByClingBranderRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByClingBranderRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingCorrodingShotRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingCorrodingShotRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingCorrodingShotRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingSmokeRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingSmokeRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingSmokeRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingThunderStrikeRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_aggregate", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingThunderStrikeRibbon._aggregate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingThunderStrikeRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingThunderStrikeRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingThunderStrikeRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByFireCircleRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_aggregate", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByFireCircleRibbon._aggregate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByFireCircleRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByFireCircleRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByFireCircleRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByHealthAddedRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_extractExtraValue", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByHealthAddedRibbon._extractExtraValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByHealthAddedRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByHealthAddedRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByHealthAddedRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByMinefieldRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByMinefieldRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByMinefieldRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedBySpawnedBotHitRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedBySpawnedBotHitRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedBySpawnedBotHitRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedCriticalHitRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedCriticalHitRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedCriticalHitRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ReceivedDamageByUnknownSourceRibbon__extraValue", 
    "createFromFeedbackEvent", 
    "getDamageSource", 
    "getExtraValue", 
    "setExtraValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon.createFromFeedbackEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ribbonID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon.getDamageSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon.getExtraValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon.setExtraValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageHitRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageHitRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageHitRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireDamageZoneRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getDamageSource", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireDamageZoneRibbon.getDamageSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireDamageZoneRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireDamageZoneRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireDamageZoneRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireHitRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireHitRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireHitRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedHERocketDamageRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedHERocketDamageRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedHERocketDamageRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedRamHitRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedRamHitRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedRamHitRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedWorldCollisionHitRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedWorldCollisionHitRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedWorldCollisionHitRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_aggregate", 
    "_canAggregate", 
    "_id", 
    "_isAggregating", 
    "aggregate", 
    "createFromFeedbackEvent", 
    "getFormatter", 
    "getID", 
    "getType", 
    "isAggregating", 
    "isRoleBonus"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon._aggregate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon._canAggregate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon.aggregate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon.createFromFeedbackEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ribbonID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon.getFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon.isAggregating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon.isRoleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getRibbonClass"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory.getRibbonClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonSingleClassFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_RibbonSingleClassFactory__cls", 
    "getRibbonClass"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonSingleClassFactory.getRibbonClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonSingleClassFactory"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_RibbonsCache__ribbons", 
    "_RibbonsCache__typeToIDs", 
    "add", 
    "clear", 
    "get", 
    "iterByType", 
    "pop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbonID, default)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache.iterByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache.pop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_isRoleBonus", 
    "_role", 
    "createFromFeedbackEvent", 
    "isRoleBonus", 
    "role"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon.createFromFeedbackEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ribbonID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon.isRoleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon.role

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_canAggregate", 
    "_extractExtraValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon._canAggregate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon._extractExtraValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_canAggregate", 
    "_extractExtraValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon._canAggregate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon._extractExtraValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_aggregate", 
    "_canAggregate", 
    "_extraValue", 
    "_extractExtraValue", 
    "_targetVehID", 
    "createFromFeedbackEvent", 
    "getDamageSource", 
    "getExtraValue", 
    "getVehicleID", 
    "setExtraValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon._aggregate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon._canAggregate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon._extractExtraValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon.createFromFeedbackEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ribbonID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon.getDamageSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon.getExtraValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon.getVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon.setExtraValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SpawnedBotCausedDamageRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SpawnedBotCausedDamageRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SpawnedBotCausedDamageRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StaticDeathZoneRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_aggregate", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StaticDeathZoneRibbon._aggregate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StaticDeathZoneRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StaticDeathZoneRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StaticDeathZoneRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StunAssistRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StunAssistRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StunAssistRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._TrackAssistRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._TrackAssistRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._TrackAssistRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_WeatherZoneRibbon__weatherZoneID", 
    "_aggregate", 
    "_canAggregate", 
    "createFromFeedbackEvent", 
    "getType", 
    "getWeatherZoneID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon._aggregate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon._canAggregate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon.createFromFeedbackEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ribbonID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon.getWeatherZoneID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WorldCollisionHitRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WorldCollisionHitRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WorldCollisionHitRibbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._createRibbonFromPlayerFeedbackEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (aggregator, ribbonID, event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._isRoleBonus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._logger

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

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.createRibbonsAggregator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.defaultdict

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

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.defaultdict"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldZoneRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldZoneRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldZoneRibbon._aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldZoneRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldZoneRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicAbilityAssist - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicAbilityAssist - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicAbilityAssist.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicAbilityAssist - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicAbilityAssist.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BattleshipRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BattleshipRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BattleshipRibbon._aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BattleshipRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BattleshipRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedCriticalHitRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedCriticalHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedCriticalHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._TrackAssistRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._TrackAssistRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._TrackAssistRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryCriticalHitRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedCriticalHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryCriticalHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryCriticalHitRibbon.getDamageSource (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon.getPerkID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon._canAggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersHitRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingThunderStrikeRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingThunderStrikeRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingThunderStrikeRibbon._aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingThunderStrikeRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingThunderStrikeRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.FEEDBACK_EVENT_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingSmokeRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingSmokeRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingSmokeRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedHERocketDamageRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedHERocketDamageRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedHERocketDamageRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureBlocked - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureBlocked - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureBlocked.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedBySpawnedBotHitRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedBySpawnedBotHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedBySpawnedBotHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalHitRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalHitRibbon._extractExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WorldCollisionHitRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WorldCollisionHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WorldCollisionHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CausedDamageRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CausedDamageRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CausedDamageRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldDamageRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldDamageRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldDamageRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregatorPlayer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregatorPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregatorPlayer._aggregateRibbons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregatorPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregatorPlayer._onPlayerFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RamHitRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RamHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RamHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._AssistRibbonClassFactory - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._AssistRibbonClassFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._AssistRibbonClassFactory.getRibbonClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FireHitRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FireHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FireHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedBerserkerHitRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedBerserkerHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedBerserkerHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon.getWeatherZoneID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon._aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon._canAggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.packCrits (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.packDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.unpackEntityDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.unpackCrits (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.unpackAttackReason (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.unpackVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.unpackDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.packVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedDamageHitRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedDamageHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedDamageHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedDamageHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedDamageHitRibbon.getDamageSource (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByClingBranderRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByClingBranderRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByClingBranderRibbon._aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByClingBranderRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByClingBranderRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.DAMAGE_SOURCE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalRibbonClassFactory - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalRibbonClassFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalRibbonClassFactory.getRibbonClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon._extractExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon._canAggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon._extractTargetsAmount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon._aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon.getTargetsAmount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedWorldCollisionHitRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedWorldCollisionHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedWorldCollisionHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByMinefieldRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByMinefieldRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByMinefieldRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryFireHitRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryFireHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryFireHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDefenderBonus - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDefenderBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDefenderBonus.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByFireCircle - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByFireCircle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByFireCircle.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon.getPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon._aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator.suspend (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator.resume (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._onPostMortemSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__filterRibbons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__getSortedList (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._onPlayerFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._aggregateRibbons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._onPerksChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator.getRibbon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator.clearRibbonsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator.resetRibbonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__onRespawnBaseMoving (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryDamageRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryDamageRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryDamageRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageHitRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryReceivedDamageHitRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryReceivedDamageHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryReceivedDamageHitRibbon.getDamageSource (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByCorrodingShot - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByCorrodingShot - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByCorrodingShot.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory.getRibbonClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDestroyed - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDestroyed - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDestroyed.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDestroyed - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDestroyed.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDestroyed - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDestroyed.getExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StaticDeathZoneRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StaticDeathZoneRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StaticDeathZoneRibbon._aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StaticDeathZoneRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StaticDeathZoneRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicRecoveryRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicRecoveryRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicRecoveryRibbon.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicRecoveryRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicRecoveryRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicRecoveryRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicRecoveryRibbon.getExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon.isAggregating (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon.getFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon.getID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon.isRoleBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon.aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon._aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon._canAggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged.getExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged._aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged._canAggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersFireHitRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersFireHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersFireHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator.max (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireHitRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._HERocketDamageRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._HERocketDamageRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._HERocketDamageRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemiesStunRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemiesStunRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemiesStunRibbon._extractTargetsAmount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemiesStunRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemiesStunRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemiesStunRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemiesStunRibbon.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DamageRibbonClassFactory - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DamageRibbonClassFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DamageRibbonClassFactory.getRibbonClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByThunderStrike - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByThunderStrike - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByThunderStrike.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon.setExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon.getExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon.getDamageSource (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StunAssistRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StunAssistRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StunAssistRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedRamHitRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedRamHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedRamHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedDamageHitRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedDamageHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedDamageHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedDamageHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedDamageHitRibbon.getDamageSource (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedFireHitRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedFireHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedFireHitRibbon.getDamageSource (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonSingleClassFactory - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonSingleClassFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonSingleClassFactory.getRibbonClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon._extractExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon._canAggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon._extractExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon._canAggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon.getExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon._extractExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon.getExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon.getDamageSource (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon.setExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon._aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon._canAggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon.getVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BlockedDamageRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BlockedDamageRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BlockedDamageRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.defaultdict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.defaultdict.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DeathZoneRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DeathZoneRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DeathZoneRibbon._aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DeathZoneRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DeathZoneRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedFireHitRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedFireHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedFireHitRibbon.getDamageSource (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache.pop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache.add (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache.iterByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructiblesDefended - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructiblesDefended - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructiblesDefended.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructiblesDefended - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructiblesDefended.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructiblesDefended - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructiblesDefended.getExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseDefenceRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseDefenceRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseDefenceRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingCorrodingShotRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingCorrodingShotRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingCorrodingShotRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RadioAssistRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RadioAssistRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RadioAssistRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryHitRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryReceivedCriticalHitRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedCriticalHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryReceivedCriticalHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryReceivedCriticalHitRibbon.getDamageSource (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireDamageZoneRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireDamageZoneRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireDamageZoneRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireDamageZoneRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireDamageZoneRibbon.getDamageSource (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByArtilleryRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByArtilleryRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByArtilleryRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon.getExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon.getVehIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon.getTotalExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon._aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon._canAggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryHitRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByHealthAddedRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByHealthAddedRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByHealthAddedRibbon._extractExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByHealthAddedRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByHealthAddedRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.DAMAGE_SOURCE_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon.getSessionID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon._canAggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByClingBrander - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByClingBrander - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByClingBrander.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicEnemySectorCapturedRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicEnemySectorCapturedRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicEnemySectorCapturedRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.ATTACK_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyDetectionRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyDetectionRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyDetectionRibbon._extractTargetsAmount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyDetectionRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyDetectionRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyDetectionRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyDetectionRibbon._extractExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon.role (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon.isRoleBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._AirStrikeDamageRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._AirStrikeDamageRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._AirStrikeDamageRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedCriticalHitRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedCriticalHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedCriticalHitRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedCriticalHitRibbon.getDamageSource (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByFireCircleRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByFireCircleRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByFireCircleRibbon._aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByFireCircleRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByFireCircleRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.BATTLE_EFFICIENCY_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon._extractExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon._canAggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SpawnedBotCausedDamageRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SpawnedBotCausedDamageRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SpawnedBotCausedDamageRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByAirStrikeRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByAirStrikeRibbon - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByAirStrikeRibbon.getType (Runtime class dictionary)