# battle_royale.gui.battle_control.controllers.br_battle_sounds

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/battle_royale.gui.battle_control.controllers.br_battle_sounds
- **Objects:** 301
- **Updated:** 2026-12-02 10:57:35

## Objects

### battle_royale.gui.battle_control.controllers.br_battle_sounds

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 85, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_PERIOD", 
    "ATTACK_REASON", 
    "AirDropEvent", 
    "AirDropSoundPlayer", 
    "ArenaPeriodSoundPlayer", 
    "ArenaTypeSoundPlayer", 
    "BATTLE_EVENT_TYPE", 
    "BRBattleSoundController", 
    "BREventParams", 
    "BREvents", 
    "BRStates", 
    "BaseEfficiencySoundPlayer", 
    "BattleReplay", 
    "BattleRoyaleComponents", 
    "BattleRoyaleEquipments", 
    "BerserkerSoundPlayer", 
    "BigWorld", 
    "BomberHitSoundPlayer", 
    "COUNTDOWN_STATE", 
    "CallbackDelayer", 
    "ClingBranderSoundPlayer", 
    "DIRECT_DETECTION_TYPE", 
    "DeathScreenSoundPlayer", 
    "DeathzoneSoundPlayer", 
    "EQUIPMENT_STAGES", 
    "EVENT_BUS_SCOPE", 
    "EnemiesAmountSoundPlayer", 
    "EquipmentComponentSoundPlayer", 
    "EquipmentSoundPlayer", 
    "FEEDBACK_EVENT_ID", 
    "GUI_ITEM_TYPE", 
    "IAbstractPeriodView", 
    "IBattleSessionProvider", 
    "IProgressionListener", 
    "IRadarListener", 
    "ISpawnListener", 
    "IVehicleCountListener", 
    "IViewComponentsCtrlListener", 
    "InstallModuleSoundPlayer", 
    "KamikazeSoundPlayer", 
    "LevelSoundPlayer", 
    "LootAction", 
    "LootSoundPlayer", 
    "Matrix", 
    "MineFieldSoundPlayer", 
    "ONE_MINUTE", 
    "PERSONAL_EFFICIENCY_TYPE", 
    "PLAYER_GUI_PROPS", 
    "PhaseSoundPlayer", 
    "PostmortemSoundPlayer", 
    "RadarSoundPlayer", 
    "RevivalSoundPlayer", 
    "SelectRespawnSoundPlayer", 
    "ShotPassionSoundPlayer", 
    "SoundGroups", 
    "SoundPlayersController", 
    "StatusSoundPlayer", 
    "TIMER_VIEW_STATE", 
    "TankSoundObjectsIndexes", 
    "VEHICLE_VIEW_STATE", 
    "VehicleSpottedStatus", 
    "VehicleStateSoundPlayer", 
    "WWISE", 
    "_DamagingSmokeAreaSoundPlayer", 
    "_HealingRepairSoundPlayer", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_eventBus", 
    "g_playerEvents", 
    "getBattleRoyaleSettings", 
    "getEquipmentById", 
    "getSmokeDataByPredicate", 
    "isItemVehicleHull", 
    "isSpawnedBot", 
    "logging", 
    "vehicles", 
    "vos_collections"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ARENA_BONUS_TYPE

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

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ARENA_PERIOD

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

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ATTACK_REASON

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

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ATTACK_REASON.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, attackReason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ATTACK_REASON"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ATTACK_REASON.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ATTACK_REASON"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AIR_DROP_ENTERED", 
    "AIR_DROP_LANDED", 
    "AIR_DROP_LEFT", 
    "AIR_DROP_NXT_SPAWNED", 
    "AIR_DROP_SPAWNED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_AirDropSoundPlayer__onAirDropSpawned", 
    "destroy", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropSoundPlayer._AirDropSoundPlayer__onAirDropSpawned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropSoundPlayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropSoundPlayer.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ArenaPeriodSoundPlayer__checkBattleEnd", 
    "_ArenaPeriodSoundPlayer__sessionProvider", 
    "detachedFromCtrl", 
    "setAdditionalInfo", 
    "setLives", 
    "setPeriod", 
    "setPlayerVehicleAlive"
  ], 
  "bases": [
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView", 
    "gui.battle_control.view_components.IViewComponentsCtrlListener", 
    "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener"
  ]
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer._ArenaPeriodSoundPlayer__checkBattleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer.detachedFromCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer.setAdditionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer.setLives

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lives)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer.setPlayerVehicleAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAlive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaTypeSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "destroy", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaTypeSoundPlayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaTypeSoundPlayer"
}

**Additional Topics:** Battle Logic, Sound and Audio, Damage and Destruction, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaTypeSoundPlayer.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaTypeSoundPlayer"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE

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

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.packCrits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.packDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.packVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isVisible, isDirect, isRoleAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Sound and Audio, Battle Logic, Detection and Visibility, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.unpackAttackReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.unpackCrits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedCrits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.unpackDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.unpackEntityDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Sound and Audio, Battle Logic, BigWorld Engine, Damage and Destruction

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.unpackVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedVisibility)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Sound and Audio, Battle Logic, Detection and Visibility, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BRBattleSoundController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersController"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BREventParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "SHOT_PASSION_MULTIPLIER", 
    "setEventParam"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BREventParams.setEventParam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (paramName, paramValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BREventParams"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BREvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 72, 
  "attribute_names": [
    "AIRDROP_SPAWNED", 
    "AIRSTRIKE_AFFECTS", 
    "BATTLE_DEFEAT", 
    "BATTLE_STARTED", 
    "BATTLE_SUMMARY_SHOW", 
    "BATTLE_WIN", 
    "BERSERKER_ACTIVATION", 
    "BERSERKER_DEACTIVATION", 
    "BERSERKER_PULSE_RED", 
    "BR_CLING_BRANDER_DESTROYED", 
    "BR_FIRE_CIRCLE_ENTERED", 
    "BR_FIRE_CIRCLE_LEFT", 
    "BR_RESULT_PROGRESS_BAR_STOP", 
    "BR_SHOT_PASSION_AFFECT", 
    "BR_SHOT_PASSION_AFFECT_OFF", 
    "BR_SMOKE_DAMGE_AREA_ENTER", 
    "BR_SMOKE_DAMGE_AREA_EXIT", 
    "CHARGE_REVIVAL", 
    "DEATHZONE_ENTER", 
    "DEATHZONE_EXIT", 
    "ENEMY_KILLED", 
    "EQUIPMENT_ACTIVATED", 
    "EQUIPMENT_DEACTIVATED", 
    "EQUIPMENT_PREPARING", 
    "HEAL_POINT_ENTER", 
    "HEAL_POINT_EXIT", 
    "INSTALL_MODULE", 
    "INSTALL_MODULE_CHASSIS", 
    "INSTALL_MODULE_HULL", 
    "KAMIKAZE_DETECTED", 
    "KAMIKAZE_HITS_TARGET", 
    "KAMIKAZE_TARGET_LOST", 
    "LEVEL_UP", 
    "LEVEL_UP_MAX", 
    "LOOT_PICKUP_DONE", 
    "LOOT_PICKUP_START", 
    "LOOT_PICKUP_STOP", 
    "MINEFIELD_ACTIVATION", 
    "MINEFIELD_HIT_TARGET", 
    "MINEFIELD_TIMER", 
    "MINEFIELD_TIMER_RTPC", 
    "MINEFIELD_TIMER_STOP", 
    "PHASE_MIDDLE", 
    "PLATOON_REVIVAL_POSSIBLE", 
    "PLATOON_REVIVAL_POSSIBLE_SOON", 
    "PLAYER_LEVEL_MIDDLE", 
    "RADAR_ACTIVATED", 
    "RADAR_ACTIVATED_SQUAD", 
    "REBORN", 
    "REPAIR_POINT_ENTER", 
    "REPAIR_POINT_EXIT", 
    "REVIVAL_EXPIRE_SOON", 
    "REVIVAL_IMPOSSIBLE", 
    "SOLO_ENEMIES_AMOUNT", 
    "SPAWN_ALLY", 
    "SPAWN_MINE", 
    "SPAWN_TIMER", 
    "SPAWN_TIMER_WARNING", 
    "SQUAD_ENEMIES_AMOUNT", 
    "TRAP_POINT_ENTER", 
    "TRAP_POINT_EXIT", 
    "UPGRADE_PANEL_HIDE", 
    "UPGRADE_PANEL_SHOW", 
    "VEH_CONFIGURATOR_HIDE", 
    "VEH_CONFIGURATOR_SHOW", 
    "getSoundObject", 
    "playSound", 
    "playSoundPos"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BREvents.getSoundObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BREvents"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BREvents.playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BREvents"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BREvents.playSoundPos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (eventName, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BREvents"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BRStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "STATE_BR", 
    "STATE_BR_OFF", 
    "STATE_BR_ON", 
    "STATE_DEATHZONE", 
    "STATE_DEATHZONE_IN", 
    "STATE_DEATHZONE_OUT", 
    "STATE_PHASE", 
    "STATE_PHASE_FINAL", 
    "STATE_PHASE_MIDDLE", 
    "STATE_PHASE_START", 
    "STATE_POSTMORTEM", 
    "STATE_POSTMORTEM_OFF", 
    "STATE_POSTMORTEM_ON", 
    "STATE_STATUS", 
    "STATE_STATUS_COMBAT", 
    "STATE_STATUS_EXPLORING", 
    "setState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BRStates.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (stateName, stateValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BRStates"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BaseEfficiencySoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BaseEfficiencySoundPlayer__sessionProvider", 
    "_onEfficiencyReceived", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BaseEfficiencySoundPlayer._onEfficiencyReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BaseEfficiencySoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BaseEfficiencySoundPlayer._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BaseEfficiencySoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BaseEfficiencySoundPlayer._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BaseEfficiencySoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BattleRoyaleComponents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "FIRE_CIRCLE", 
    "SHOT_PASSION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BattleRoyaleEquipments

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AFTER_BURNING", 
    "ARCADE_SMOKE", 
    "BERSERKER", 
    "BOMBER", 
    "CLING_BRANDER", 
    "CORRODING_SHOT", 
    "FIRE_CIRCLE", 
    "HEAL_POINT", 
    "KAMIKAZE", 
    "LARGE_REPAIRKIT", 
    "MINE_FIELD", 
    "REGENERATION_KIT", 
    "REPAIR_POINT", 
    "SELF_BUFF", 
    "SHOT_PASSION", 
    "SMOKE", 
    "SMOKE_WITH_DAMAGE", 
    "THUNDER_STRIKE", 
    "TRAP_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_BerserkerSoundPlayer__stopEffect", 
    "_BerserkerSoundPlayer__updateEffect", 
    "_onSwitchViewPoint", 
    "_onVehicleStateUpdated", 
    "destroy"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer._BerserkerSoundPlayer__stopEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Visual Effects, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer._BerserkerSoundPlayer__updateEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Visual Effects, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer._onSwitchViewPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer"
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BomberHitSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_BomberHitSoundPlayer__DAMAGE_TYPE", 
    "_onEfficiencyReceived"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BomberHitSoundPlayer._onEfficiencyReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BomberHitSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.COUNTDOWN_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "START", 
    "STOP", 
    "UNDEFINED", 
    "VISIBLE", 
    "WAIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer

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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Damage and Destruction

### battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ClingBranderSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ClingBranderSoundPlayer__CLING_BRANDER_VEH_NAME", 
    "_ClingBranderSoundPlayer__onVehicleKilled", 
    "_ClingBranderSoundPlayer__sessionProvider", 
    "destroy", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ClingBranderSoundPlayer._ClingBranderSoundPlayer__onVehicleKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ClingBranderSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ClingBranderSoundPlayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ClingBranderSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ClingBranderSoundPlayer.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ClingBranderSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.DIRECT_DETECTION_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "FORCED", 
    "ILLUMINATION_FLARE", 
    "RAYTRACE", 
    "RECON", 
    "SIGHT_POINTER_DETECTION", 
    "SIGHT_POINTER_IN_SECTOR", 
    "SPECIAL_RECON", 
    "SPECIAL_SIXTH_SENSE_TYPES", 
    "STEALTH_RADAR", 
    "UNSPOTTED"
  ], 
  "bases": []
}

**Additional Topics:** Sound and Audio, Battle Logic, Detection and Visibility, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathScreenSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_DeathScreenSoundPlayer__onShowDeathScreen", 
    "_DeathScreenSoundPlayer__sessionProvider", 
    "destroy", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathScreenSoundPlayer._DeathScreenSoundPlayer__onShowDeathScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathScreenSoundPlayer"
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathScreenSoundPlayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathScreenSoundPlayer"
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Damage and Destruction

### battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathScreenSoundPlayer.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathScreenSoundPlayer"
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_DeathzoneSoundPlayer__stopEvent", 
    "_onSwitchViewPoint", 
    "_onVehicleStateUpdated", 
    "destroy"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer._DeathzoneSoundPlayer__stopEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer._onSwitchViewPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer"
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EQUIPMENT_STAGES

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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EQUIPMENT_STAGES.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.EQUIPMENT_STAGES"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EnemiesAmountSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_EnemiesAmountSoundPlayer__sessionProvider", 
    "setFrags", 
    "setVehicles"
  ], 
  "bases": [
    "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EnemiesAmountSoundPlayer.setFrags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, frags, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.EnemiesAmountSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EnemiesAmountSoundPlayer.setVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count, _, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.EnemiesAmountSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_EquipmentComponentSoundPlayer__eventsSubscriber", 
    "_EquipmentComponentSoundPlayer__onVehicleControlling", 
    "_EquipmentComponentSoundPlayer__sessionProvider", 
    "_getComponentName", 
    "_getEquipmentName", 
    "_onEquipmentComponentUpdated", 
    "_stopSounds", 
    "destroy", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Sound and Audio, Battle Logic

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer._EquipmentComponentSoundPlayer__onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Sound and Audio, Battle Logic

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer._getComponentName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Sound and Audio, Battle Logic

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer._getEquipmentName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Sound and Audio, Battle Logic

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer._onEquipmentComponentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentName, vehicleID, equipmentInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Sound and Audio, Battle Logic

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer._stopSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Sound and Audio, Battle Logic

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Sound and Audio, Battle Logic

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Sound and Audio, Battle Logic

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_EquipmentSoundPlayer__onEquipmentUpdated", 
    "_EquipmentSoundPlayer__sessionProvider", 
    "detachedFromCtrl", 
    "setPlayerVehicleAlive"
  ], 
  "bases": [
    "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener", 
    "gui.battle_control.view_components.IViewComponentsCtrlListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer._EquipmentSoundPlayer__onEquipmentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer.detachedFromCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer.setPlayerVehicleAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAlive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.FEEDBACK_EVENT_ID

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

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "hideCountdown", 
    "hideTotalTime", 
    "setAdditionalInfo", 
    "setCountdown", 
    "setPeriod", 
    "setState", 
    "setTotalTime", 
    "updateBattleCtx"
  ], 
  "bases": [
    "gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher"
  ]
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.hideCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView"
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.hideTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView"
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.setAdditionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView"
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.setCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView"
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView"
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView"
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.setTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView"
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.updateBattleCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView"
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider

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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Visual Effects, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Ballistics and Shells, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "MAX_PERCENT_AMOUNT", 
    "onMaxLvlAchieved", 
    "selectVehicleModule", 
    "setAverageBattleLevel", 
    "setUpgradeDisabled", 
    "setUpgradeEnabled", 
    "setVehicleChangeResponse", 
    "setVehicleChanged", 
    "setVehicleVisualChangingFinished", 
    "setVehicleVisualChangingStarted", 
    "updateData", 
    "vehicleChangeRequestSent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.onMaxLvlAchieved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.selectVehicleModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.setAverageBattleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.setUpgradeDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cooldownTime, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.setUpgradeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.setVehicleChangeResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, success)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.setVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, newModuleIntCD, vehicleRecreated)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.setVehicleVisualChangingFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.setVehicleVisualChangingStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaLevelData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.vehicleChangeRequestSent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, successfullySent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "radarActivated", 
    "radarActivationFailed", 
    "radarInfoReceived", 
    "radarIsReady", 
    "reset", 
    "startTimeOut", 
    "timeOutDone"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener.radarActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, radarRadius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener.radarActivationFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener.radarInfoReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, radarInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener.radarIsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isReady)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener.startTimeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener.timeOutDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "closeSpawnPoints", 
    "componentChanged", 
    "onSelectPoint", 
    "setSpawnPoints", 
    "showSpawnPoints", 
    "updateBlockToResurrectTime", 
    "updateCloseTime", 
    "updateLives", 
    "updatePoint", 
    "updateRespawnTime", 
    "updateTeammateRespawnTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.closeSpawnPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.componentChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener"
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.onSelectPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pointId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.setSpawnPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.showSpawnPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.updateBlockToResurrectTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blockTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.updateCloseTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.updateLives

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, livesLeft, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.updatePoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId, pointId, prevPointId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.updateRespawnTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.updateTeammateRespawnTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "setFrags", 
    "setLives", 
    "setPlayerVehicleAlive", 
    "setTotalCount", 
    "setVehicles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener.setFrags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, frags, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener.setLives

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lives)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener.setPlayerVehicleAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAlive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener.setTotalCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles, teams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener.setVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count, vehicles, teamsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IViewComponentsCtrlListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "detachedFromCtrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IViewComponentsCtrlListener.detachedFromCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IViewComponentsCtrlListener"
}

**Additional Topics:** User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.InstallModuleSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_InstallModuleSoundPlayer__PLAYER_MIDDLE_LEVEL", 
    "_InstallModuleSoundPlayer__sessionProvider", 
    "setVehicleChangeResponse"
  ], 
  "bases": [
    "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener", 
    "gui.battle_control.view_components.IViewComponentsCtrlListener"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.InstallModuleSoundPlayer.setVehicleChangeResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, success)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.InstallModuleSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_KamikazeSoundPlayer__KAMIKAZE_VEH_NAME", 
    "_KamikazeSoundPlayer__onVehicleEnterWorld", 
    "_KamikazeSoundPlayer__onVehicleKilled", 
    "_KamikazeSoundPlayer__sessionProvider", 
    "destroy", 
    "init", 
    "updateVehiclesStats"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer._KamikazeSoundPlayer__onVehicleEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vProxy, vInfo, guiProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer._KamikazeSoundPlayer__onVehicleKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer.updateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.LevelSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_LevelSoundPlayer__sessionProvider", 
    "updateData"
  ], 
  "bases": [
    "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.LevelSoundPlayer.updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaLevelData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.LevelSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.LootAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "PICKUP_FAILED", 
    "PICKUP_STARTED", 
    "PICKUP_SUCCEEDED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.LootSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_onSwitchViewPoint", 
    "_onVehicleStateUpdated"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.LootSoundPlayer._onSwitchViewPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.LootSoundPlayer"
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.LootSoundPlayer._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.LootSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "applyPoint", 
    "applyToAxis", 
    "applyToOrigin", 
    "applyV4Point", 
    "applyVector", 
    "determinant", 
    "get", 
    "getElement", 
    "invert", 
    "invertOrthonormal", 
    "isMirrored", 
    "lookAt", 
    "orthogonalProjection", 
    "perspectiveProjection", 
    "pitch", 
    "postMultiply", 
    "preMultiply", 
    "roll", 
    "scale", 
    "set", 
    "setElement", 
    "setIdentity", 
    "setRotateX", 
    "setRotateY", 
    "setRotateYPR", 
    "setRotateZ", 
    "setScale", 
    "setTranslate", 
    "setZero", 
    "translation", 
    "yaw"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.applyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.applyToAxis

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.applyToOrigin

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.applyV4Point

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.applyVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.determinant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.get

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

get(self: Math.Matrix, arg0: int, arg1: int) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.getElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.invert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.invertOrthonormal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.isMirrored

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.lookAt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.orthogonalProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.perspectiveProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.postMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.preMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.roll

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setIdentity

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, BigWorld Engine, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setRotateX

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setRotateY

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setRotateYPR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setRotateZ

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setScale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setTranslate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.translation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.MineFieldSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_onEfficiencyReceived"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.MineFieldSoundPlayer._onEfficiencyReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.MineFieldSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ONE_MINUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.PERSONAL_EFFICIENCY_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ASSIST_DAMAGE", 
    "BLOCKED_DAMAGE", 
    "DAMAGE", 
    "RECEIVED_CRITICAL_HITS", 
    "RECEIVED_DAMAGE", 
    "STUN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_PhaseSoundPlayer__averageLevel", 
    "_PhaseSoundPlayer__currentState", 
    "_PhaseSoundPlayer__enemyTeamsCount", 
    "_PhaseSoundPlayer__finalPhaseEnemiesCount", 
    "_PhaseSoundPlayer__middlePhaseAverageLevel", 
    "_PhaseSoundPlayer__setSoundState", 
    "_PhaseSoundPlayer__updatePhase", 
    "setAverageBattleLevel", 
    "setVehicles"
  ], 
  "bases": [
    "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener", 
    "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer._PhaseSoundPlayer__setSoundState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer._PhaseSoundPlayer__updatePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer.setAverageBattleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer.setVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, __, teamsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.PostmortemSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "setPlayerVehicleAlive"
  ], 
  "bases": [
    "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.PostmortemSoundPlayer.setPlayerVehicleAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAlive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.PostmortemSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RadarSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "radarInfoReceived"
  ], 
  "bases": [
    "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RadarSoundPlayer.radarInfoReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, radarInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RadarSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_RevivalSoundPlayer__REVIVAL_IMPOSSIBLE_LIVES_AMOUNT", 
    "_RevivalSoundPlayer__getAlly", 
    "_RevivalSoundPlayer__getTimeGoneFromStart", 
    "_RevivalSoundPlayer__isRevivalPossible", 
    "_RevivalSoundPlayer__isSquad", 
    "_RevivalSoundPlayer__isSummonedVehicle", 
    "_RevivalSoundPlayer__onLivesChanged", 
    "_RevivalSoundPlayer__onPeriodChange", 
    "_RevivalSoundPlayer__onPlayerVehicleAliveChanged", 
    "_RevivalSoundPlayer__onVehicleKilled", 
    "_RevivalSoundPlayer__revivalExpiresSoon", 
    "_RevivalSoundPlayer__revivalImpossible", 
    "_RevivalSoundPlayer__sessionProvider", 
    "_subscribe", 
    "_unsubscribe", 
    "destroy", 
    "init"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__getAlly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__getTimeGoneFromStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (endTime, length)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__isRevivalPossible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__isSquad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__isSummonedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (veh)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__onLivesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lives)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__onPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, length, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__onPlayerVehicleAliveChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAlive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__onVehicleKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__revivalExpiresSoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__revivalImpossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_SelectRespawnSoundPlayer__selectEndingSoonTime", 
    "onSelectPoint", 
    "setCountdown", 
    "updatePoint"
  ], 
  "bases": [
    "battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener", 
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer.onSelectPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pointId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer.setCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer.updatePoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId, pointId, prevPointId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ShotPassionSoundPlayer__isActive", 
    "_ShotPassionSoundPlayer__sessionProvider", 
    "_getComponentName", 
    "_getEquipmentName", 
    "_onEquipmentComponentUpdated", 
    "_stopSounds", 
    "destroy"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer._getComponentName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer"
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer._getEquipmentName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer._onEquipmentComponentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, vehicleID, equipmentInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Sound and Audio, Battle Logic

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer._stopSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.SoundPlayersController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "destroy", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.SoundPlayersController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.SoundPlayersController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.SoundPlayersController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.SoundPlayersController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_StatusSoundPlayer__ON_OBSERVED_DURATION", 
    "_StatusSoundPlayer__onObservationDone", 
    "_StatusSoundPlayer__onObservedByEnemy", 
    "_StatusSoundPlayer__onVehicleEnterWorld", 
    "_StatusSoundPlayer__onVehicleFeedbackReceived", 
    "_StatusSoundPlayer__onVehicleLeaveWorld", 
    "_StatusSoundPlayer__updateStatus", 
    "destroy", 
    "init"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer._StatusSoundPlayer__onObservationDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Detection and Visibility, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer._StatusSoundPlayer__onObservedByEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, detectionType, isObserved)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer._StatusSoundPlayer__onVehicleEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vProxy, vInfo, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer._StatusSoundPlayer__onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, vehicleID, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer._StatusSoundPlayer__onVehicleLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer._StatusSoundPlayer__updateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.TIMER_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CRITICAL", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.TankSoundObjectsIndexes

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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.VEHICLE_VIEW_STATE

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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleSpottedStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "DEFAULT", 
    "SPOTTED", 
    "UNSPOTTED"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Detection and Visibility, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer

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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer._onSwitchViewPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer"
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_DamagingSmokeAreaSoundPlayer__isEquipmentWithDamage", 
    "_DamagingSmokeAreaSoundPlayer__stopEvent", 
    "_onSwitchViewPoint", 
    "_onVehicleStateUpdated", 
    "destroy"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Visual Effects, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer._DamagingSmokeAreaSoundPlayer__isEquipmentWithDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, Damage and Destruction, Visual Effects

### battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer._DamagingSmokeAreaSoundPlayer__stopEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Visual Effects, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer._onSwitchViewPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer"
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Visual Effects

### battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Visual Effects, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Visual Effects

### battle_royale.gui.battle_control.controllers.br_battle_sounds._HealingRepairSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_onVehicleStateUpdated"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds._HealingRepairSoundPlayer._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds._HealingRepairSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds._logger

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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.g_playerEvents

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

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.battle_control.controllers.br_battle_sounds.getBattleRoyaleSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.getEquipmentById

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (equipmentId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.getSmokeDataByPredicate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (smokeInfo, predicate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Visual Effects, Equipment and Consumables

### battle_royale.gui.battle_control.controllers.br_battle_sounds.isItemVehicleHull

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.controllers.br_battle_sounds.isSpawnedBot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleTags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

## Relationships

- battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer._onSwitchViewPoint (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer._DamagingSmokeAreaSoundPlayer__stopEvent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer._DamagingSmokeAreaSoundPlayer__isEquipmentWithDamage (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BattleRoyaleEquipments - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BaseEfficiencySoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BaseEfficiencySoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.BaseEfficiencySoundPlayer._subscribe (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BaseEfficiencySoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.BaseEfficiencySoundPlayer._unsubscribe (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BaseEfficiencySoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.BaseEfficiencySoundPlayer._onEfficiencyReceived (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BREvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BREvents - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.BREvents.playSound (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BREvents - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.BREvents.getSoundObject (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BREvents - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.BREvents.playSoundPos (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.preMultiply (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.perspectiveProjection (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.set (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.get (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.applyVector (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setElement (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setScale (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.applyToAxis (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.postMultiply (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.lookAt (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.invertOrthonormal (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.pitch (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.translation (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.yaw (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setRotateY (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setRotateX (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setTranslate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setRotateZ (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.applyToOrigin (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.orthogonalProjection (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.scale (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.applyV4Point (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.getElement (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setRotateYPR (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.roll (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.invert (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.determinant (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setZero (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.applyPoint (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.isMirrored (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setIdentity (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds - **IMPORTS** -> WWISE (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.LootSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.LootSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.LootSoundPlayer._onSwitchViewPoint (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.LootSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.LootSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer - **INHERITS** -> battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer - **INHERITS** -> gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer.updatePoint (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer.setCountdown (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer.onSelectPoint (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer - **INHERITS** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer - **INHERITS** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer.setVehicles (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer._PhaseSoundPlayer__setSoundState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer._PhaseSoundPlayer__updatePhase (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer.setAverageBattleLevel (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.PERSONAL_EFFICIENCY_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer._stopSounds (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer._getComponentName (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer._getEquipmentName (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer._onEquipmentComponentUpdated (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer._BerserkerSoundPlayer__stopEffect (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer._onSwitchViewPoint (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer._BerserkerSoundPlayer__updateEffect (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.COUNTDOWN_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer - **INHERITS** -> gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer - **INHERITS** -> gui.battle_control.view_components.IViewComponentsCtrlListener (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer - **INHERITS** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer.setPeriod (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer._ArenaPeriodSoundPlayer__checkBattleEnd (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer.setAdditionalInfo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer.detachedFromCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer.setLives (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer.setPlayerVehicleAlive (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EnemiesAmountSoundPlayer - **INHERITS** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EnemiesAmountSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.EnemiesAmountSoundPlayer.setVehicles (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EnemiesAmountSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.EnemiesAmountSoundPlayer.setFrags (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.FEEDBACK_EVENT_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener.setPlayerVehicleAlive (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener.setTotalCount (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener.setFrags (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener.setVehicles (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener.setLives (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.LootAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer._onSwitchViewPoint (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer._subscribe (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer._unsubscribe (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RadarSoundPlayer - **INHERITS** -> battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RadarSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.RadarSoundPlayer.radarInfoReceived (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds - **IMPORTS** -> gui.battle_control.arena_info.vos_collections (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.InstallModuleSoundPlayer - **INHERITS** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.InstallModuleSoundPlayer - **INHERITS** -> gui.battle_control.view_components.IViewComponentsCtrlListener (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.InstallModuleSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.InstallModuleSoundPlayer.setVehicleChangeResponse (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.vehicleChangeRequestSent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.setVehicleVisualChangingFinished (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.setVehicleChangeResponse (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.setVehicleVisualChangingStarted (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.setVehicleChanged (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.setUpgradeEnabled (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.updateData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.selectVehicleModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.setUpgradeDisabled (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.setAverageBattleLevel (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.onMaxLvlAchieved (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.LevelSoundPlayer - **INHERITS** -> battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.LevelSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.LevelSoundPlayer.updateData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathScreenSoundPlayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathScreenSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathScreenSoundPlayer.init (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathScreenSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathScreenSoundPlayer.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathScreenSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathScreenSoundPlayer._DeathScreenSoundPlayer__onShowDeathScreen (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BomberHitSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BomberHitSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.BomberHitSoundPlayer._onEfficiencyReceived (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.updateCloseTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.showSpawnPoints (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.updateRespawnTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.updateLives (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.onSelectPoint (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.updateBlockToResurrectTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.closeSpawnPoints (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.updateTeammateRespawnTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.updatePoint (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.setSpawnPoints (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.componentChanged (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.SoundPlayersController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.SoundPlayersController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.SoundPlayersController.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.SoundPlayersController - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.SoundPlayersController.init (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BRBattleSoundController - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayersController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener.reset (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener.radarInfoReceived (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener.startTimeOut (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener.radarActivationFailed (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener.radarActivated (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener.radarIsReady (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener.timeOutDone (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer._stopSounds (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer._EquipmentComponentSoundPlayer__onVehicleControlling (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer._getComponentName (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer.init (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer._getEquipmentName (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer._onEquipmentComponentUpdated (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.packCrits (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.packDamage (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.unpackEntityDamage (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.unpackCrits (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.unpackAttackReason (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.unpackVisibility (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.unpackDamage (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.packVisibility (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.TankSoundObjectsIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaTypeSoundPlayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaTypeSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaTypeSoundPlayer.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaTypeSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaTypeSoundPlayer.init (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropSoundPlayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropSoundPlayer.init (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropSoundPlayer._AirDropSoundPlayer__onAirDropSpawned (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropSoundPlayer.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer.delayCallback (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer.stopCallback (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IViewComponentsCtrlListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IViewComponentsCtrlListener - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IViewComponentsCtrlListener.detachedFromCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ClingBranderSoundPlayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ClingBranderSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ClingBranderSoundPlayer.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ClingBranderSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ClingBranderSoundPlayer._ClingBranderSoundPlayer__onVehicleKilled (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ClingBranderSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ClingBranderSoundPlayer.init (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EQUIPMENT_STAGES - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BattleRoyaleComponents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__onLivesChanged (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__isSquad (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__isRevivalPossible (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__getTimeGoneFromStart (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__onVehicleKilled (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__isSummonedVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._unsubscribe (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__revivalImpossible (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer.init (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._subscribe (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__onPlayerVehicleAliveChanged (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__revivalExpiresSoon (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__getAlly (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__onPeriodChange (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.PostmortemSoundPlayer - **INHERITS** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.PostmortemSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.PostmortemSoundPlayer.setPlayerVehicleAlive (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleSpottedStatus - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer._KamikazeSoundPlayer__onVehicleKilled (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer.updateVehiclesStats (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer._KamikazeSoundPlayer__onVehicleEnterWorld (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer.init (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds - **IMPORTS** -> logging (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer - **INHERITS** -> battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer - **INHERITS** -> gui.battle_control.view_components.IViewComponentsCtrlListener (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer.setPlayerVehicleAlive (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer.detachedFromCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer._EquipmentSoundPlayer__onEquipmentUpdated (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ATTACK_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ATTACK_REASON - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ATTACK_REASON.getIndex (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ATTACK_REASON - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.ATTACK_REASON.getValue (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer._onSwitchViewPoint (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer._DeathzoneSoundPlayer__stopEvent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds._HealingRepairSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds._HealingRepairSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds._HealingRepairSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView - **INHERITS** -> gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.setPeriod (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.hideTotalTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.setTotalTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.hideCountdown (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.setCountdown (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.updateBattleCtx (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.setAdditionalInfo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.setState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.TIMER_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BRStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BRStates - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.BRStates.setState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.MineFieldSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.MineFieldSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.MineFieldSoundPlayer._onEfficiencyReceived (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer._StatusSoundPlayer__onObservationDone (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer._StatusSoundPlayer__onVehicleFeedbackReceived (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer._StatusSoundPlayer__onVehicleLeaveWorld (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer._StatusSoundPlayer__updateStatus (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer._StatusSoundPlayer__onObservedByEnemy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer.init (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer._StatusSoundPlayer__onVehicleEnterWorld (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BREventParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BREventParams - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.br_battle_sounds.BREventParams.setEventParam (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)