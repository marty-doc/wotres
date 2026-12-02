# gui.battle_control.controllers.personal_efficiency_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.personal_efficiency_ctrl
- **Objects:** 138
- **Updated:** 2026-12-02 11:04:09

## Objects

### gui.battle_control.controllers.personal_efficiency_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BitmaskHelper", 
    "Event", 
    "IBattleController", 
    "PersonalEfficiencyController", 
    "_AGGREGATED_DAMAGE_EFFICIENCY_TYPES", 
    "_CriticalHitsEfficiencyInfo", 
    "_DamageEfficiencyInfo", 
    "_DestructibleDamagedEfficiencyInfo", 
    "_ETYPE", 
    "_EfficiencyInfo", 
    "_FEEDBACK_EVENT_TYPE_TO_PERSONAL_EFFICIENCY_TYPE", 
    "_FET", 
    "_FeedbackEventEfficiencyInfo", 
    "_LOG_MAX_LEN", 
    "_createEfficiencyInfoFromFeedbackEvent", 
    "absolute_import", 
    "createEfficiencyCtrl", 
    "defaultdict", 
    "deque", 
    "range", 
    "weakref"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.BATTLE_CTRL_ID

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "add", 
    "addIfNot", 
    "getSetBitIndexes", 
    "getSetBitsCount", 
    "hasAllBitsSet", 
    "hasAnyBitSet", 
    "isBitSet", 
    "iterateInt64SetBitsIndexes", 
    "iterateSetBitsIndexes", 
    "remove", 
    "removeIfHas"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.addIfNot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.getSetBitIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.getSetBitsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.hasAllBitsSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.hasAnyBitSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.isBitSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, bitIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.iterateInt64SetBitsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.iterateSetBitsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.removeIfHas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.IBattleController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.IBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.IBattleController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.IBattleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_onPlayerFeedbackReceived", 
    "_onPlayerSummaryFeedbackReceived", 
    "_onVehicleChanged", 
    "getControllerID", 
    "getLoogedEfficiency", 
    "getTotalEfficiency", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController._onPlayerFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController._onPlayerSummaryFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController._onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController.getLoogedEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, types)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController.getTotalEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_CriticalHitsEfficiencyInfo__critsExtra", 
    "getAttackerMechanicShotMode", 
    "getCritsCount", 
    "getShellType", 
    "isArtilleryEqDamage", 
    "isBattleshipStrike", 
    "isBerserker", 
    "isBomberEqDamage", 
    "isBombersDamage", 
    "isClingBrander", 
    "isClingBranderRam", 
    "isCorrodingShot", 
    "isDamagingSmoke", 
    "isDeathZone", 
    "isDestroyerStrike", 
    "isFire", 
    "isFireCircle", 
    "isFireDamageZone", 
    "isFortArtilleryEqDamage", 
    "isMinefield", 
    "isMinefieldZone", 
    "isProtectionZoneDamage", 
    "isRam", 
    "isShellGold", 
    "isShot", 
    "isStaticDeathZone", 
    "isThunderStrike", 
    "isWorldCollision"
  ], 
  "bases": [
    "gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo"
  ]
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.getAttackerMechanicShotMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.getCritsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.getShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

**Additional Topics:** Ballistics and Shells, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isArtilleryEqDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Aiming and Accuracy, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isBattleshipStrike

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isBerserker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isBomberEqDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isBombersDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isClingBrander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isClingBranderRam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isCorrodingShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isDamagingSmoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isDestroyerStrike

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isFireCircle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isFireDamageZone

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isFortArtilleryEqDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Aiming and Accuracy, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isMinefield

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isMinefieldZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isProtectionZoneDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isRam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isShellGold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

**Additional Topics:** Ballistics and Shells, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isStaticDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isThunderStrike

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isWorldCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "_DamageEfficiencyInfo__damage", 
    "getAttackReasonID", 
    "getAttackerMechanicShotMode", 
    "getDamage", 
    "getSecondaryAttackReasonID", 
    "getShellType", 
    "isArtilleryEqDamage", 
    "isBattleshipStrike", 
    "isBerserker", 
    "isBomberEqDamage", 
    "isBombersDamage", 
    "isClingBrander", 
    "isClingBranderRam", 
    "isCorrodingShot", 
    "isDamagingSmoke", 
    "isDeathZone", 
    "isDestroyerStrike", 
    "isFire", 
    "isFireCircle", 
    "isFireDamageZone", 
    "isFortArtilleryEqDamage", 
    "isHERocket", 
    "isHidden", 
    "isMineFieldDamage", 
    "isMinefield", 
    "isMinefieldZone", 
    "isProtectionZoneDamage", 
    "isRam", 
    "isShellGold", 
    "isShot", 
    "isSpawnedBotExplosion", 
    "isSpawnedBotRam", 
    "isStaticDeathZone", 
    "isThunderStrike", 
    "isWorldCollision"
  ], 
  "bases": [
    "gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo"
  ]
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.getAttackReasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.getAttackerMechanicShotMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.getDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.getSecondaryAttackReasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.getShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Ballistics and Shells, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isArtilleryEqDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isBattleshipStrike

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isBerserker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isBomberEqDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isBombersDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isClingBrander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isClingBranderRam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isCorrodingShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isDamagingSmoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isDestroyerStrike

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isFireCircle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isFireDamageZone

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isFortArtilleryEqDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isHERocket

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isMineFieldDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isMinefield

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isMinefieldZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isProtectionZoneDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Armor and Protection, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isRam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isShellGold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Ballistics and Shells, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isSpawnedBotExplosion

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isSpawnedBotRam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isStaticDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isThunderStrike

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isWorldCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_DestructibleDamagedEfficiencyInfo__damage", 
    "getAttackReasonID", 
    "getAttackerMechanicShotMode", 
    "getDamage", 
    "isArtilleryEqDamage", 
    "isBattleshipStrike", 
    "isBomberEqDamage", 
    "isBombersDamage", 
    "isClingBrander", 
    "isDeathZone", 
    "isDestroyerStrike", 
    "isHERocket", 
    "isMinefieldZone", 
    "isProtectionZoneDamage", 
    "isShot", 
    "isStaticDeathZone"
  ], 
  "bases": [
    "gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo"
  ]
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.getAttackReasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.getAttackerMechanicShotMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.getDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isArtilleryEqDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isBattleshipStrike

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isBomberEqDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isBombersDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isClingBrander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isDestroyerStrike

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isHERocket

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isMinefieldZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isProtectionZoneDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

**Additional Topics:** Armor and Protection, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isStaticDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._ETYPE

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._EfficiencyInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_EfficiencyInfo__type", 
    "getAttackerMechanicShotMode", 
    "getType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._EfficiencyInfo.getAttackerMechanicShotMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._EfficiencyInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._EfficiencyInfo.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._EfficiencyInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._FET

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_FeedbackEventEfficiencyInfo__arenaVehID", 
    "_FeedbackEventEfficiencyInfo__battleEventType", 
    "getArenaVehicleID", 
    "getBattleEventType"
  ], 
  "bases": [
    "gui.battle_control.controllers.personal_efficiency_ctrl._EfficiencyInfo"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo.getArenaVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo.getBattleEventType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._LOG_MAX_LEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl._createEfficiencyInfoFromFeedbackEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.createEfficiencyCtrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (setup, feedback, vehStateCtrl)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.defaultdict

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

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.defaultdict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.deque

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.deque.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the right side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.deque"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.deque.appendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the left side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.deque"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.deque.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove all elements from the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.deque"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.deque.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.count(value) -> integer -- return number of occurrences of value

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.deque"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.deque.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the right side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.deque"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.deque.extendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the left side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.deque"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.deque.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the rightmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.deque"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.deque.popleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the leftmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.deque"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.deque.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.remove(value) -- remove first occurrence of value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.deque"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.deque.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.reverse() -- reverse *IN PLACE*

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.deque"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.deque.rotate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Rotate the deque n steps to the right (default n=1).  If n is negative, rotates left.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.deque"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.range"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.range"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.range"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.range"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.range"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.personal_efficiency_ctrl.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.range"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.controllers.personal_efficiency_ctrl.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.battle_control.controllers.personal_efficiency_ctrl.defaultdict - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.defaultdict.copy (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.deque - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.personal_efficiency_ctrl.deque - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.deque.extend (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.deque - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.deque.appendleft (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.deque - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.deque.popleft (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.deque - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.deque.pop (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.deque - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.deque.remove (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.deque - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.deque.append (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.deque - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.deque.reverse (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.deque - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.deque.count (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.deque - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.deque.rotate (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.deque - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.deque.clear (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.deque - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.deque.extendleft (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._EfficiencyInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.personal_efficiency_ctrl._EfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._EfficiencyInfo.getType (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._EfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._EfficiencyInfo.getAttackerMechanicShotMode (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo - **INHERITS** -> gui.battle_control.controllers.personal_efficiency_ctrl._EfficiencyInfo (Runtime class __bases__)
- gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo.getBattleEventType (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo.getArenaVehicleID (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo - **INHERITS** -> gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo (Runtime class __bases__)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isBattleshipStrike (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isBombersDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isProtectionZoneDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isClingBrander (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.getAttackReasonID (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.getDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isDeathZone (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.getAttackerMechanicShotMode (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isStaticDeathZone (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isDestroyerStrike (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isArtilleryEqDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isMinefieldZone (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isShot (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isBomberEqDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isHERocket (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.getSetBitIndexes (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.getSetBitsCount (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.hasAllBitsSet (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.iterateInt64SetBitsIndexes (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.remove (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.add (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.isBitSet (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.removeIfHas (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.hasAnyBitSet (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.addIfNot (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.iterateSetBitsIndexes (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.IBattleController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.personal_efficiency_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._ETYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo - **INHERITS** -> gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo (Runtime class __bases__)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isBattleshipStrike (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.getShellType (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.getCritsCount (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isBombersDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isProtectionZoneDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isBerserker (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isClingBrander (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isMinefield (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isFireDamageZone (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isCorrodingShot (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isDeathZone (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isClingBranderRam (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.getAttackerMechanicShotMode (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isStaticDeathZone (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isFire (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isDestroyerStrike (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isThunderStrike (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isArtilleryEqDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isFortArtilleryEqDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isMinefieldZone (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isShot (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isBomberEqDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isShellGold (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isWorldCollision (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isFireCircle (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isDamagingSmoke (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isRam (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._FET - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.personal_efficiency_ctrl - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.battle_control.controllers.personal_efficiency_ctrl.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- gui.battle_control.controllers.personal_efficiency_ctrl.range - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.range.count (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.range - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.range.index (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.range - **DECLARES_PROPERTY** -> gui.battle_control.controllers.personal_efficiency_ctrl.range.stop (Runtime property descriptor)
- gui.battle_control.controllers.personal_efficiency_ctrl.range - **DECLARES_PROPERTY** -> gui.battle_control.controllers.personal_efficiency_ctrl.range.start (Runtime property descriptor)
- gui.battle_control.controllers.personal_efficiency_ctrl.range - **DECLARES_PROPERTY** -> gui.battle_control.controllers.personal_efficiency_ctrl.range.step (Runtime property descriptor)
- gui.battle_control.controllers.personal_efficiency_ctrl.range - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.range._newrange__getitem_slice (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController.getTotalEfficiency (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController.getLoogedEfficiency (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController._onPlayerFeedbackReceived (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController._onVehicleChanged (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController._onPlayerSummaryFeedbackReceived (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **INHERITS** -> gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo (Runtime class __bases__)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isCorrodingShot (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.getShellType (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isProtectionZoneDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.getAttackReasonID (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isRam (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isDeathZone (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.getAttackerMechanicShotMode (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isThunderStrike (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isArtilleryEqDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isMinefieldZone (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isShot (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isSpawnedBotExplosion (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isHidden (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isDamagingSmoke (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isBattleshipStrike (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isBombersDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isBerserker (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isClingBrander (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isMinefield (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isFireDamageZone (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.getDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isClingBranderRam (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isMineFieldDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isStaticDeathZone (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isFire (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.getSecondaryAttackReasonID (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isDestroyerStrike (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isBomberEqDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isWorldCollision (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isSpawnedBotRam (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isShellGold (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isFortArtilleryEqDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isFireCircle (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isHERocket (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl - **IMPORTS** -> Event (Runtime module namespace reference)