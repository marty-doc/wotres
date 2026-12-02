# gui.battle_control.controllers.consumables.equipment_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.battle_control.controllers.consumables.equipment_ctrl
- **Objects:** 350
- **Updated:** 2026-12-02 11:04:02

## Objects

### gui.battle_control.controllers.consumables.equipment_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 136, 
  "attribute_names": [
    "ANIMATION_TYPES", 
    "ARENA_BONUS_TYPE", 
    "BATTLE_CTRL_ID", 
    "BATTLE_MARKERS_CONSTS", 
    "BaseAbilityItem", 
    "BasePassiveAbilityItem", 
    "BaseReplayAbilityItem", 
    "BigWorld", 
    "CGFAbilityItem", 
    "CGFPassiveAbilityItem", 
    "CGFReplayAbilityItem", 
    "CGFReplayPassiveAbilityItem", 
    "CONST_CONTAINER", 
    "CTRL_MODE_NAME", 
    "DynComponentsGroupItem", 
    "DynComponentsGroupPassiveItem", 
    "DynComponentsGroupPassiveReplayItem", 
    "DynComponentsGroupReplayItem", 
    "EPIC_SOUND", 
    "EQUIPMENT_STAGES", 
    "EQUIPMENT_TYPES", 
    "EquipmentSound", 
    "EquipmentsController", 
    "EquipmentsReplayPlayer", 
    "Event", 
    "IBattleController", 
    "IBattleSessionProvider", 
    "ITEM_TYPES", 
    "IgnoreEntitySelection", 
    "InCooldownError", 
    "MethodsRules", 
    "NeedEntitySelection", 
    "NotApplyingError", 
    "NotReadyError", 
    "Optional", 
    "POI_EQUIPMENT_TAG", 
    "PoiTypesByPoiEquipmentName", 
    "PoiUnavailableError", 
    "R", 
    "ReprInjector", 
    "SoftException", 
    "SoundGroups", 
    "VEHICLE_COMPLEX_ITEMS", 
    "VEHICLE_SETTING", 
    "_ActivationError", 
    "_AfterburningItem", 
    "_ArcadeArtilleryItem", 
    "_ArcadeBomberItem", 
    "_ArcadeMineFieldEpicBattleItem", 
    "_ArcadeMineFieldItem", 
    "_ArcadeSmokeItem", 
    "_ArtilleryAOEFort", 
    "_ArtilleryItem", 
    "_AutoItem", 
    "_BattleRoyaleBomber", 
    "_BattleRoyaleSmokeItem", 
    "_BomberItem", 
    "_DAMAGE_PANEL_EQUIPMENT", 
    "_EQUIPMENT_TAG_TO_ITEM", 
    "_EpicArtilleryItem", 
    "_EquipmentItem", 
    "_EventArtilleryItem", 
    "_ExpandedItem", 
    "_ExtinguisherItem", 
    "_GameplayConsumableItem", 
    "_InspireItem", 
    "_MedKitItem", 
    "_OrderItem", 
    "_PoiArtilleryItem", 
    "_PoiEquipmentItemVS", 
    "_REPLAY_EQUIPMENT_TAG_TO_ITEM", 
    "_ReconItem", 
    "_RefillEquipmentItem", 
    "_RegenerationKitItem", 
    "_RepairCrewAndModules", 
    "_RepairKitItem", 
    "_RepairPointItem", 
    "_ReplayAfterburningItem", 
    "_ReplayArcadeArtilleryItem", 
    "_ReplayArtilleryAOEFort", 
    "_ReplayArtilleryItem", 
    "_ReplayBomberItem", 
    "_ReplayItem", 
    "_ReplayLargeRepairKitBattleRoyaleItem", 
    "_ReplayMedKitItem", 
    "_ReplayOrderItem", 
    "_ReplayPoiArtilleryItem", 
    "_ReplayPoiEquipmentItemVS", 
    "_ReplayPoiRadarItem", 
    "_ReplayReconItem", 
    "_ReplayRegenerationKitBattleRoyaleItem", 
    "_ReplayRepairKitItem", 
    "_ReplaySmokeItem", 
    "_SmokeItem", 
    "_StealthRadarItem", 
    "_TriggerItem", 
    "_VisualScriptItem", 
    "_getBomberItem", 
    "_getInitialTagsAndClass", 
    "_getSmokeItem", 
    "_isBattleRoyaleBattle", 
    "_logger", 
    "_poiItemFactory", 
    "_replayPoiItemFactory", 
    "_replayTriggerItemFactory", 
    "_triggerItemFactory", 
    "absolute_import", 
    "artefacts", 
    "avatar_getter", 
    "backport", 
    "collectEquipmentItem", 
    "collectEquipmentTrigger", 
    "dependency", 
    "division", 
    "findFirst", 
    "forEach", 
    "getShotTargetInfo", 
    "i18n", 
    "itertools", 
    "listvalues", 
    "logging", 
    "makeExtraName", 
    "namedtuple", 
    "partial", 
    "round", 
    "vehicle_getter", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.ANIMATION_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CENTER_COUNTER", 
    "DARK_COLOR_TRANSFORM", 
    "FILL_PARTIALLY", 
    "GREEN_GLOW_HIDE", 
    "GREEN_GLOW_SHOW", 
    "MOVE_GREEN_BAR_DOWN", 
    "MOVE_GREEN_BAR_UP", 
    "MOVE_ORANGE_BAR_DOWN", 
    "MOVE_ORANGE_BAR_UP", 
    "NONE", 
    "SHOW_COUNTER_GREEN", 
    "SHOW_COUNTER_ORANGE", 
    "TIMER_INVISIBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.ARENA_BONUS_TYPE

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

**Additional Topics:** Battle Logic

### gui.battle_control.controllers.consumables.equipment_ctrl.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 80, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getCooldownSeconds", 
    "_getDurationSeconds", 
    "getEntitiesIterator", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem._getCooldownSeconds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem._getDurationSeconds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem.getEntitiesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.BasePassiveAbilityItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "canActivate"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.BasePassiveAbilityItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.BasePassiveAbilityItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_BaseReplayAbilityItem__cooldownTime", 
    "getCooldownPercents", 
    "getReplayTimeRemaining", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem.getCooldownPercents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem.getReplayTimeRemaining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.CGFAbilityItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.CGFPassiveAbilityItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.BasePassiveAbilityItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.CGFReplayAbilityItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.CGFReplayPassiveAbilityItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.CTRL_MODE_NAME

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

### gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupPassiveItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.BasePassiveAbilityItem"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupReplayItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.battle_control.controllers.consumables.equipment_ctrl.EPIC_SOUND

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 71, 
  "attribute_names": [
    "BF_EB_AIRSTRIKE_ATK", 
    "BF_EB_AIRSTRIKE_DEF", 
    "BF_EB_AIR_STRIKE_WARNING", 
    "BF_EB_AIR_SUPPORT", 
    "BF_EB_ALL_ENEMIES_DESTROYED", 
    "BF_EB_BASE_CAPTURE_SIREN_SOUND", 
    "BF_EB_CLOSED_ZONE_ARTILLERY", 
    "BF_EB_ENTER_CLOSED_ZONE", 
    "BF_EB_ENTER_PROTECTION_ZONE", 
    "BF_EB_EQUIPMENT_SOUND_LIST", 
    "BF_EB_GENERAL", 
    "BF_EB_GLOBAL_MESSAGE", 
    "BF_EB_HQ_DESTROYED_ATK_OR_DEF", 
    "BF_EB_LANDING_ZONE_PROTECTION", 
    "BF_EB_MAIN_OBJECTIVES_ALL_DOWN", 
    "BF_EB_MAIN_OBJECTIVES_ONE_DESTROYED", 
    "BF_EB_MAIN_OBJECTIVES_ONLY_ONE_LEFT", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_ATK", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_DEF", 
    "BF_EB_NEW_OBJECTIVE", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_ATK", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_DEF", 
    "BF_EB_RANK_UP", 
    "BF_EB_RECOVERY_CANCELED", 
    "BF_EB_RECOVERY_REQUESTED", 
    "BF_EB_RECOVERY_SUCCESSFUL", 
    "BF_EB_REINFORCEMENTS_ARRIVED", 
    "BF_EB_REINFORCEMENTS_CEASED", 
    "BF_EB_RETREAT_SUCCESSFUL", 
    "BF_EB_SPECIFIC_TIME", 
    "BF_EB_START_BATTLE", 
    "BF_EB_STOP_TICKING", 
    "BF_EB_TIME_OUT", 
    "BF_EB_VO_MESSAGES", 
    "BF_EB_WPN_ZONE_PROTECTION", 
    "BF_EB_ZONE_CAPTURED_ATK", 
    "BF_EB_ZONE_CAPTURED_DEF", 
    "BF_EB_ZONE_CONTESTED_ATK", 
    "BF_EB_ZONE_CONTESTED_DEF", 
    "EB_ABILITY_MINEFIELD_APPLY", 
    "EB_ABILITY_MINEFIELD_BLOCK", 
    "EB_ABILITY_MINEFIELD_HITS_TARGET", 
    "EB_ABILITY_RENOVATION_COMPLETED", 
    "EB_ABILITY_STEALTH_START", 
    "EB_ABILITY_STEALTH_STOP", 
    "EB_READY_FOR_DEPLOYMENT", 
    "EB_TANKS_UNLOCKED", 
    "EB_UI_ADD_TIME_EMERGENCE", 
    "EB_UI_CANNON_DESTRUCTION_CROSS", 
    "EB_UI_CANNON_DESTRUCTION_DISAPPEARANCE", 
    "EB_UI_CANNON_DESTRUCTION_EMERGENCE", 
    "EB_UI_REPPAIR_POINT_COMPLETED", 
    "EB_UI_REPPAIR_POINT_PROGRESS", 
    "EB_UI_REPPAIR_POINT_PROGRESS_STOP", 
    "EB_VO_RESERVE_UNLOCKED", 
    "EB_VO_RESERVE_UPGRADED", 
    "EB_VO_TANKS_UNLOCKED", 
    "EPIC_MSG_SOUNDS_ENABLED", 
    "EQUIPMENT_ACTIVATED", 
    "GAMEMODE_DEFAULT", 
    "GAMEMODE_GROUP", 
    "GAMEMODE_STATE", 
    "GUI_MAIN_AWARD", 
    "GUI_REWARD_SCREEN", 
    "HANGAR", 
    "PROGRESS_PAGE_ENTER", 
    "PROGRESS_PAGE_EXIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EQUIPMENT_STAGES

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

### gui.battle_control.controllers.consumables.equipment_ctrl.EQUIPMENT_STAGES.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EQUIPMENT_STAGES"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EQUIPMENT_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "battleAbilities", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "regular", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "battleBoosters", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.EQUIPMENT_TYPES"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentSound

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_soundMap", 
    "getSounds", 
    "playReady", 
    "playSound"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentSound.getSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentSound"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentSound.playReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentSound"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentSound.playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentSound"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "_EquipmentsController__arena", 
    "_EquipmentsController__equipmentCount", 
    "_EquipmentsController__preferredPosition", 
    "_doChangeSetting", 
    "_eManager", 
    "_equipments", 
    "_findExtendItem", 
    "_order", 
    "canActivate", 
    "cancel", 
    "changeSetting", 
    "changeSettingByTag", 
    "clear", 
    "consumePreferredPosition", 
    "createItem", 
    "getActivationCode", 
    "getControllerID", 
    "getEquipment", 
    "getEquipmentByIDx", 
    "getEquipmentByName", 
    "getEquipmentNameByID", 
    "getEquipments", 
    "getOrderedEquipments", 
    "getOrderedEquipmentsLayout", 
    "hasEquipment", 
    "hideMarker", 
    "iterEquipmentsByTag", 
    "notifyPlayerVehicleSet", 
    "onCombatEquipmentUsed", 
    "onEquipmentAdded", 
    "onEquipmentCooldownInPercent", 
    "onEquipmentCooldownTime", 
    "onEquipmentMarkerShown", 
    "onEquipmentReset", 
    "onEquipmentUpdated", 
    "onEquipmentsCleared", 
    "resetEquipment", 
    "setEquipment", 
    "setServerPrevStage", 
    "showMarker", 
    "startControl", 
    "stopControl", 
    "updateMapCase"
  ], 
  "bases": [
    "gui.shared.utils.MethodsRules.MethodsRules", 
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController._doChangeSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController._findExtendItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, isReplay, name, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.changeSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.changeSettingByTag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.consumePreferredPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.createItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, descriptor, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getActivationCode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getEquipmentByIDx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getEquipmentByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getEquipmentNameByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getOrderedEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getOrderedEquipmentsLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.hasEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.hideMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.iterEquipmentsByTag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.notifyPlayerVehicleSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.resetEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.setEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.setServerPrevStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.showMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.updateMapCase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_EquipmentsReplayPlayer__callbackID", 
    "_EquipmentsReplayPlayer__callbackTimeID", 
    "_EquipmentsReplayPlayer__percentGetters", 
    "_EquipmentsReplayPlayer__percents", 
    "_EquipmentsReplayPlayer__tick", 
    "_EquipmentsReplayPlayer__tickInSeconds", 
    "_EquipmentsReplayPlayer__timeGetters", 
    "_EquipmentsReplayPlayer__timeLoop", 
    "_EquipmentsReplayPlayer__timeLoopInSeconds", 
    "_EquipmentsReplayPlayer__times", 
    "canActivate", 
    "changeSetting", 
    "changeSettingByTag", 
    "clear", 
    "createItem", 
    "getActivationCode", 
    "setEquipment"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__tickInSeconds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__timeLoop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__timeLoopInSeconds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer.changeSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer.changeSettingByTag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer.createItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, descriptor, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer.getActivationCode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer.setEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleController"
}

**Additional Topics:** Battle Logic

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleController"
}

**Additional Topics:** Battle Logic

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleController"
}

**Additional Topics:** Battle Logic

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider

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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.ITEM_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IgnoreEntitySelection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError"
  ]
}

**Additional Topics:** Entities and Components

### gui.battle_control.controllers.consumables.equipment_ctrl.InCooldownError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "clear", 
    "delay", 
    "delayable", 
    "isDelayerProcessed", 
    "isSkipable", 
    "processDelayer", 
    "skip", 
    "skipListenerNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.delay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName, notification, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.delayable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.isDelayerProcessed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.isSkipable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.processDelayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.skip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.skipListenerNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wrapper)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.NeedEntitySelection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError"
  ]
}

**Additional Topics:** Entities and Components

### gui.battle_control.controllers.consumables.equipment_ctrl.NotApplyingError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.battle_control.controllers.consumables.equipment_ctrl.POI_EQUIPMENT_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

poiEquipment

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### gui.battle_control.controllers.consumables.equipment_ctrl.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.ReprInjector"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.ReprInjector"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ActivationError(key, ctx)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "key"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ActivationError object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ActivationError object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError.key

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_ACTIVATED_SOUND_ID", 
    "_ALMOST_CHARGED_SOUND_ID", 
    "_AfterburningItem__almostChargedSound", 
    "_AfterburningItem__almostChargedSoundCbId", 
    "_AfterburningItem__cleanAlmostReadySound", 
    "_AfterburningItem__cleanFullReadySound", 
    "_AfterburningItem__createAndPlaySound", 
    "_AfterburningItem__fullyChargedSoundCbId", 
    "_AfterburningItem__playSoundOnce", 
    "_AfterburningItem__playingSoundObj", 
    "_AfterburningItem__processReadyStateSounds", 
    "_AfterburningItem__totalConsumingTime", 
    "_AfterburningItem__totalCooldownTime", 
    "_AfterburningItem__totalDeployingTime", 
    "_AfterburningItem__totalRechargingTime", 
    "_EXAUSTED_SOUND_ID", 
    "_FULL_CHARGE_DELAY_SOUND_TIME", 
    "_STOPPED_BY_USER_SOUND_ID", 
    "_cleanReadyStageSounds", 
    "_playAlmostChargedSound", 
    "_playChargedSound", 
    "_prevTimeRemaining", 
    "_soundUpdate", 
    "becomeReady", 
    "canActivate", 
    "clear", 
    "getEntitiesIterator", 
    "getTags", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._AfterburningItem__cleanAlmostReadySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._AfterburningItem__cleanFullReadySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._AfterburningItem__createAndPlaySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._AfterburningItem__playSoundOnce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._AfterburningItem__processReadyStateSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeRemaining)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._cleanReadyStageSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._playAlmostChargedSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._playChargedSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._soundUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevQuantity, quantity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem.becomeReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem.getEntitiesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getAimingControlMode", 
    "getMarker", 
    "getMarkerColor"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem"
  ]
}

**Additional Topics:** Aiming and Accuracy

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem.getAimingControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem"
}

**Additional Topics:** Aiming and Accuracy

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem.getMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem"
}

**Additional Topics:** Aiming and Accuracy

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem.getMarkerColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem"
}

**Additional Topics:** Aiming and Accuracy

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeBomberItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getErrorMsg", 
    "getAimingControlMode"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeBomberItem._getErrorMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeBomberItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeBomberItem.getAimingControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeBomberItem"
}

**Additional Topics:** Aiming and Accuracy

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldEpicBattleItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getAimingControlMode", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldEpicBattleItem.getAimingControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldEpicBattleItem"
}

**Additional Topics:** Aiming and Accuracy

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldEpicBattleItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldEpicBattleItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getAimingControlMode"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldItem.getAimingControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldItem"
}

**Additional Topics:** Aiming and Accuracy

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeSmokeItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getErrorMsg", 
    "getAimingControlMode"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._SmokeItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeSmokeItem._getErrorMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeSmokeItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeSmokeItem.getAimingControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeSmokeItem"
}

**Additional Topics:** Aiming and Accuracy

### gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getMarker", 
    "getMarkerColor"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem.getMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem.getMarkerColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AutoItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "canActivate"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AutoItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AutoItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._BattleRoyaleBomber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getErrorMsg"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._BattleRoyaleBomber._getErrorMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._BattleRoyaleBomber"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._BattleRoyaleSmokeItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getErrorMsg"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._SmokeItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._BattleRoyaleSmokeItem._getErrorMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._BattleRoyaleSmokeItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getAimingControlMode", 
    "getMarker"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem.getAimingControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem.getMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._DAMAGE_PANEL_EQUIPMENT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "EXTINGUISHER", 
    "MEDKIT", 
    "REPAIRKIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 65, 
  "attribute_names": [
    "_animationType", 
    "_descriptor", 
    "_getMarkerConfig", 
    "_getMarkerConfigName", 
    "_getMarkerConfigTextColor", 
    "_index", 
    "_isLocked", 
    "_prevQuantity", 
    "_prevStage", 
    "_quantity", 
    "_serverPrevStage", 
    "_soundUpdate", 
    "_stage", 
    "_tags", 
    "_timeRemaining", 
    "_totalTime", 
    "activate", 
    "alreadyReady", 
    "becomeAvailable", 
    "becomeReady", 
    "canActivate", 
    "canDeactivate", 
    "clear", 
    "deactivate", 
    "getActivationCode", 
    "getAnimationType", 
    "getDescriptor", 
    "getEnemyMarker", 
    "getEnemyMarkerColor", 
    "getEntitiesIterator", 
    "getEquipmentID", 
    "getMarker", 
    "getMarkerColor", 
    "getPrevQuantity", 
    "getPrevStage", 
    "getQuantity", 
    "getStage", 
    "getTags", 
    "getTimeRemaining", 
    "getTotalTime", 
    "index", 
    "isAvailableToUse", 
    "isAvatar", 
    "isInCooldown", 
    "isInPreparing", 
    "isLocked", 
    "isQuantityUsed", 
    "isReady", 
    "isReusable", 
    "isValid", 
    "setIndex", 
    "setLocked", 
    "setQuantity", 
    "setServerPrevStage", 
    "showMarker", 
    "showMinimapMarker", 
    "update", 
    "updateMapCase", 
    "wasPreparationCanceled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem._getMarkerConfig

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem._getMarkerConfigName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem._getMarkerConfigTextColor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem._soundUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevQuantity, quantity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.activate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.alreadyReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.becomeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.becomeReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.canDeactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getActivationCode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getAnimationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getEnemyMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getEnemyMarkerColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getEntitiesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getEquipmentID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getMarkerColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getPrevQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getPrevStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getTimeRemaining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isAvailableToUse

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

**Additional Topics:** Entities and Components

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isInCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isInPreparing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isQuantityUsed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isReusable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.setIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.setLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLocked)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.setQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.setServerPrevStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevStage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.showMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.showMinimapMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

**Additional Topics:** Battle Interface and HUD

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.updateMapCase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.wasPreparationCanceled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_canActivate", 
    "_canApplyForEntity", 
    "_getEntitiesAreSafeKey", 
    "_getEntityIsSafeKey", 
    "_getEntityUserString", 
    "canActivate", 
    "getActivationCode"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem._canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem._canApplyForEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityName, deviceStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem"
}

**Additional Topics:** Entities and Components

### gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem._getEntitiesAreSafeKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem._getEntityIsSafeKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem"
}

**Additional Topics:** Entities and Components

### gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem._getEntityUserString

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem"
}

**Additional Topics:** Entities and Components

### gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem.getActivationCode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ExtinguisherItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "canActivate", 
    "getActivationCode"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem", 
    "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ExtinguisherItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ExtinguisherItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ExtinguisherItem.getActivationCode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ExtinguisherItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._GameplayConsumableItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getEntitiesIterator", 
    "getTags"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._GameplayConsumableItem.getEntitiesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._GameplayConsumableItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._GameplayConsumableItem.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._GameplayConsumableItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._InspireItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ACTIVATION_COOLDOWN", 
    "_OrderItem__sessionProvider", 
    "_getErrorMsg", 
    "_lastActivationTime", 
    "_needActivateMapCase", 
    "activate", 
    "canActivate", 
    "deactivate", 
    "getAimingControlMode", 
    "update", 
    "updateMapCase"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem._getErrorMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem._needActivateMapCase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem.activate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem.getAimingControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem.updateMapCase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._PoiEquipmentItemVS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getErrorMsg", 
    "canActivate"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._PoiEquipmentItemVS._getErrorMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._PoiEquipmentItemVS"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._PoiEquipmentItemVS.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._PoiEquipmentItemVS"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReconItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getMarker"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReconItem.getMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReconItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "canActivate", 
    "getActivationCode", 
    "getAnimationType"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem.getActivationCode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem.getAnimationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getEntitiesAreSafeKey", 
    "_getEntityUserString", 
    "canActivate", 
    "getEntitiesIterator"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules._getEntitiesAreSafeKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules._getEntityUserString

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules"
}

**Additional Topics:** Entities and Components

### gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules.getEntitiesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_canActivate", 
    "_getEntitiesAreSafeKey", 
    "_getEntityIsSafeKey", 
    "_getEntityUserString", 
    "getEntitiesIterator"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem", 
    "gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem._canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem._getEntitiesAreSafeKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem._getEntityIsSafeKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem"
}

**Additional Topics:** Entities and Components

### gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem._getEntityUserString

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem"
}

**Additional Topics:** Entities and Components

### gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem.getEntitiesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RepairPointItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getEntitiesIterator", 
    "getTags"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RepairPointItem.getEntitiesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RepairPointItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RepairPointItem.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RepairPointItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_ACTIVATED_SOUND_ID", 
    "_ALMOST_CHARGED_SOUND_ID", 
    "_EXAUSTED_SOUND_ID", 
    "_FULL_CHARGE_DELAY_SOUND_TIME", 
    "_ReplayAfterburningItem__almostChargedSound", 
    "_ReplayAfterburningItem__almostChargedSoundCbId", 
    "_ReplayAfterburningItem__cleanAlmostReadySound", 
    "_ReplayAfterburningItem__cleanFullReadySound", 
    "_ReplayAfterburningItem__createAndPlaySound", 
    "_ReplayAfterburningItem__fullyChargedSoundCbId", 
    "_ReplayAfterburningItem__playSoundOnce", 
    "_ReplayAfterburningItem__playingSoundObj", 
    "_ReplayAfterburningItem__processReadyStateSounds", 
    "_ReplayAfterburningItem__totalConsumingTime", 
    "_ReplayAfterburningItem__totalCooldownTime", 
    "_ReplayAfterburningItem__totalDeployingTime", 
    "_ReplayAfterburningItem__totalRechargingTime", 
    "_STOPPED_BY_USER_SOUND_ID", 
    "_cleanReadyStageSounds", 
    "_playAlmostChargedSound", 
    "_playChargedSound", 
    "_prevTimeRemaining", 
    "_soundUpdate", 
    "becomeReady", 
    "canActivate", 
    "clear", 
    "getEntitiesIterator", 
    "getTags", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._ReplayAfterburningItem__cleanAlmostReadySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._ReplayAfterburningItem__cleanFullReadySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._ReplayAfterburningItem__createAndPlaySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._ReplayAfterburningItem__playSoundOnce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._ReplayAfterburningItem__processReadyStateSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeRemaining)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._cleanReadyStageSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._playAlmostChargedSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._playChargedSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._soundUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevQuantity, quantity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem.becomeReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem.getEntitiesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArcadeArtilleryItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getMarker", 
    "getMarkerColor"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem"
  ]
}

**Additional Topics:** Aiming and Accuracy

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArcadeArtilleryItem.getMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArcadeArtilleryItem"
}

**Additional Topics:** Aiming and Accuracy

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArcadeArtilleryItem.getMarkerColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArcadeArtilleryItem"
}

**Additional Topics:** Aiming and Accuracy

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getEnemyMarker", 
    "getEnemyMarkerColor", 
    "getMarker", 
    "getMarkerColor"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort.getEnemyMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort.getEnemyMarkerColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort.getMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort.getMarkerColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getMarker", 
    "getMarkerColor"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryItem.getMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryItem.getMarkerColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayLargeRepairKitBattleRoyaleItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ReplayLargeRepairKitBattleRoyaleItem__totalCooldownTime", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayLargeRepairKitBattleRoyaleItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayLargeRepairKitBattleRoyaleItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayMedKitItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getEntitiesIterator"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayMedKitItem.getEntitiesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayMedKitItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ReplayOrderItem__sessionProvider", 
    "_needActivateMapCase", 
    "deactivate", 
    "getAimingControlMode", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem._needActivateMapCase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem.getAimingControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiArtilleryItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getErrorMsg", 
    "canActivate"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem", 
    "gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiArtilleryItem._getErrorMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiArtilleryItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiArtilleryItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiArtilleryItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiRadarItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiEquipmentItemVS"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiRadarItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiRadarItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayReconItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getMarker"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayReconItem.getMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayReconItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplaySmokeItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getMarker"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplaySmokeItem.getMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplaySmokeItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._SmokeItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getMarker"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._SmokeItem.getMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._SmokeItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._StealthRadarItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_getAimingControlMode", 
    "_getComponent", 
    "_getErrorMsg", 
    "canActivate", 
    "canDeactivate", 
    "deactivate", 
    "getAnimationType", 
    "getEntitiesIterator", 
    "update", 
    "updateMapCase"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem._getAimingControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem._getComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem"
}

**Additional Topics:** Entities and Components, User Interface

### gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem._getErrorMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem.canDeactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem.getAnimationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem.getEntitiesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem.updateMapCase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._getBomberItem

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.battle_control.controllers.consumables.equipment_ctrl._getInitialTagsAndClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descriptor, tagsToItems)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.battle_control.controllers.consumables.equipment_ctrl._logger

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

### gui.battle_control.controllers.consumables.equipment_ctrl._replayPoiItemFactory

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.battle_control.controllers.consumables.equipment_ctrl._replayTriggerItemFactory

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.battle_control.controllers.consumables.equipment_ctrl._triggerItemFactory

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.battle_control.controllers.consumables.equipment_ctrl.collectEquipmentItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (equipmentName, isReplay, args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.battle_control.controllers.consumables.equipment_ctrl.collectEquipmentTrigger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (equipmentName, isReplay)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.battle_control.controllers.consumables.equipment_ctrl.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.battle_control.controllers.consumables.equipment_ctrl.getShotTargetInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, preferredTargetPoint, gunRotator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.battle_control.controllers.consumables.equipment_ctrl.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.battle_control.controllers.consumables.equipment_ctrl.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.battle_control.controllers.consumables.equipment_ctrl.partial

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

### gui.battle_control.controllers.consumables.equipment_ctrl.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem.getAimingControlMode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem.deactivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem._needActivateMapCase (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.IgnoreEntitySelection - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.CGFReplayAbilityItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem.getEntitiesIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._ReplayAfterburningItem__createAndPlaySound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._ReplayAfterburningItem__cleanFullReadySound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._ReplayAfterburningItem__playSoundOnce (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._playAlmostChargedSound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem.getTags (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._soundUpdate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._ReplayAfterburningItem__cleanAlmostReadySound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._playChargedSound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._cleanReadyStageSounds (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._ReplayAfterburningItem__processReadyStateSounds (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem.becomeReady (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl.EQUIPMENT_STAGES - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__timeLoopInSeconds (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__tick (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer.changeSetting (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer.createItem (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer.setEquipment (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__timeLoop (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer.getActivationCode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer.changeSettingByTag (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__tickInSeconds (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._AfterburningItem__playSoundOnce (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem.getEntitiesIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._AfterburningItem__cleanFullReadySound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._cleanReadyStageSounds (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._AfterburningItem__createAndPlaySound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._playAlmostChargedSound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._AfterburningItem__cleanAlmostReadySound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem.getTags (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._soundUpdate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._playChargedSound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem.becomeReady (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._AfterburningItem__processReadyStateSounds (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayReconItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayReconItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayReconItem.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldEpicBattleItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldEpicBattleItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldEpicBattleItem.getAimingControlMode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldEpicBattleItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldEpicBattleItem.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeBomberItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeBomberItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeBomberItem.getAimingControlMode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeBomberItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeBomberItem._getErrorMsg (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem._canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem._getEntitiesAreSafeKey (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem._canApplyForEntity (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem.getActivationCode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem._getEntityUserString (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem._getEntityIsSafeKey (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupPassiveItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl.BasePassiveAbilityItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError._make (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError.ctx (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError._replace (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError._asdict (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError.key (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.equipment_ctrl.CGFReplayPassiveAbilityItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem._getDurationSeconds (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem.getEntitiesIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem._getCooldownSeconds (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentSound - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentSound - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentSound.getSounds (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentSound - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentSound.playSound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentSound - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentSound.playReady (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._BattleRoyaleSmokeItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._SmokeItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._BattleRoyaleSmokeItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._BattleRoyaleSmokeItem._getErrorMsg (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AutoItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._AutoItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._AutoItem.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.NotApplyingError - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.EPIC_SOUND - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> items.EQUIPMENT_TYPES (Instance found in module global namespace)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort.getEnemyMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort.getEnemyMarkerColor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort.getMarkerColor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem.getActivationCode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem.getAnimationType (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules._getEntitiesAreSafeKey (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules.getEntitiesIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules._getEntityUserString (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupReplayItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._GameplayConsumableItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._GameplayConsumableItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._GameplayConsumableItem.getTags (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._GameplayConsumableItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._GameplayConsumableItem.getEntitiesIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.equipment_ctrl - **IMPORTS** -> gui.battle_control.vehicle_getter (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.equipment_ctrl._InspireItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiRadarItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiEquipmentItemVS (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiRadarItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiRadarItem.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._DAMAGE_PANEL_EQUIPMENT - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem._getEntitiesAreSafeKey (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem._canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem.getEntitiesIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem._getEntityUserString (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem._getEntityIsSafeKey (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.ReprInjector - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.ReprInjector.simple (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.ReprInjector - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.ReprInjector.withParent (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem.getAimingControlMode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem.getMarkerColor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.equipment_ctrl.CGFPassiveAbilityItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl.BasePassiveAbilityItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl - **IMPORTS** -> items.artefacts (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.equipment_ctrl - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem.getReplayTimeRemaining (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem.getCooldownPercents (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._BattleRoyaleBomber - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._BattleRoyaleBomber - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._BattleRoyaleBomber._getErrorMsg (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiArtilleryItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiArtilleryItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiArtilleryItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiArtilleryItem.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiArtilleryItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiArtilleryItem._getErrorMsg (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem.getMarkerColor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._StealthRadarItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- gui.battle_control.controllers.consumables.equipment_ctrl - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReconItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReconItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReconItem.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArcadeArtilleryItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArcadeArtilleryItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArcadeArtilleryItem.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArcadeArtilleryItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArcadeArtilleryItem.getMarkerColor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem.getAimingControlMode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairPointItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairPointItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._RepairPointItem.getTags (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairPointItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._RepairPointItem.getEntitiesIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.equipment_ctrl.NeedEntitySelection - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.delayable (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.delay (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.isSkipable (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.skip (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.skipListenerNotification (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.processDelayer (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.isDelayerProcessed (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.InCooldownError - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._SmokeItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._SmokeItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._SmokeItem.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ExtinguisherItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ExtinguisherItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ExtinguisherItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ExtinguisherItem.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ExtinguisherItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ExtinguisherItem.getActivationCode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.BasePassiveAbilityItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.BasePassiveAbilityItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.BasePassiveAbilityItem.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._PoiEquipmentItemVS - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._PoiEquipmentItemVS - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._PoiEquipmentItemVS.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._PoiEquipmentItemVS - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._PoiEquipmentItemVS._getErrorMsg (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.CGFAbilityItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayLargeRepairKitBattleRoyaleItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayLargeRepairKitBattleRoyaleItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayLargeRepairKitBattleRoyaleItem.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **INHERITS** -> gui.shared.utils.MethodsRules.MethodsRules (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.consumePreferredPosition (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getEquipments (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getOrderedEquipments (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.showMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.setEquipment (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.resetEquipment (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.cancel (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getEquipmentNameByID (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getEquipmentByName (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.iterEquipmentsByTag (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getOrderedEquipmentsLayout (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.changeSetting (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.notifyPlayerVehicleSet (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.hideMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.changeSettingByTag (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getEquipment (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.hasEquipment (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController._findExtendItem (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.setServerPrevStage (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getEquipmentByIDx (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController._doChangeSetting (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.updateMapCase (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.createItem (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getActivationCode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayMedKitItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayMedKitItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayMedKitItem.getEntitiesIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryItem.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryItem.getMarkerColor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.ANIMATION_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeSmokeItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._SmokeItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeSmokeItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeSmokeItem.getAimingControlMode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeSmokeItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeSmokeItem._getErrorMsg (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplaySmokeItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplaySmokeItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplaySmokeItem.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem._getComponent (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem.getEntitiesIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem.deactivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem.updateMapCase (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem._getAimingControlMode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem._getErrorMsg (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem.canDeactivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem.getAnimationType (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem.activate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem.deactivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem._needActivateMapCase (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem.updateMapCase (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem.getAimingControlMode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem._getErrorMsg (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldItem.getAimingControlMode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.activate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getEntitiesIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getStage (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getPrevStage (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isInPreparing (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.setIndex (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isReady (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.showMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getEquipmentID (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getTimeRemaining (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getEnemyMarkerColor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getQuantity (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.index (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getDescriptor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.alreadyReady (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.deactivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isInCooldown (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getMarkerColor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem._getMarkerConfigName (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getTotalTime (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isLocked (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isAvailableToUse (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getPrevQuantity (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getAnimationType (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.becomeReady (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getTags (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isReusable (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.showMinimapMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isValid (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.setLocked (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isQuantityUsed (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.setQuantity (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getEnemyMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.setServerPrevStage (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem._soundUpdate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.wasPreparationCanceled (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.updateMapCase (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isAvatar (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem._getMarkerConfig (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getActivationCode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem._getMarkerConfigTextColor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.canDeactivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.becomeAvailable (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl.NotReadyError - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem._preRefill (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem._refillComplete (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.PoiUnavailableError - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.PoiUnavailableError - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.PoiUnavailableError._getPoiName (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem.getEntitiesIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem.getReplayTimeRemaining (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem.getCooldownPercents (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayRepairKitItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayRepairKitItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayRepairKitItem.getEntitiesIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EventArtilleryItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._EventArtilleryItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EventArtilleryItem.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EventArtilleryItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EventArtilleryItem.getMarkerColor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem.getActivationCode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiEquipmentItemVS - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiEquipmentItemVS - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._PoiEquipmentItemVS (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiEquipmentItemVS - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiEquipmentItemVS._getErrorMsg (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiEquipmentItemVS - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiEquipmentItemVS.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiEquipmentItemVS - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiEquipmentItemVS.getAnimationType (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem._getErrorMsg (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem.getMarkerColor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupPassiveReplayItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.equipment_ctrl.BATTLE_MARKERS_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.equipment_ctrl - **IMPORTS** -> itertools (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.equipment_ctrl._EpicArtilleryItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._EpicArtilleryItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EpicArtilleryItem.getAimingControlMode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EpicArtilleryItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EpicArtilleryItem.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EpicArtilleryItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._EpicArtilleryItem.getMarkerColor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayRegenerationKitBattleRoyaleItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayRegenerationKitBattleRoyaleItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayRegenerationKitBattleRoyaleItem.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem._getEntitiesAreSafeKey (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem._canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem._canApplyForEntity (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem.getEntitiesIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem._getEntityIsSafeKey (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryAOEFort - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryAOEFort - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryAOEFort.getEnemyMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryAOEFort - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryAOEFort.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryAOEFort - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryAOEFort.getEnemyMarkerColor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryAOEFort - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryAOEFort.getMarkerColor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayBomberItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayBomberItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayBomberItem.getAimingControlMode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayBomberItem - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayBomberItem.getMarker (Runtime class dictionary)