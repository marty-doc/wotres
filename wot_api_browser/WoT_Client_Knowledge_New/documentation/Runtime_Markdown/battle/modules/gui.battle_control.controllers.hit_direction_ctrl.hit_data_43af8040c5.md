# gui.battle_control.controllers.hit_direction_ctrl.hit_data

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.hit_direction_ctrl.hit_data
- **Objects:** 52
- **Updated:** 2026-12-02 11:04:07

## Objects

### gui.battle_control.controllers.hit_direction_ctrl.hit_data

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ATTACK_REASON", 
    "ATTACK_REASON_INDICES", 
    "BitmaskHelper", 
    "HIT_FLAGS", 
    "HitData", 
    "INGAME_GUI", 
    "SimpleHitData", 
    "_HIT_YAW_MAX_SMOOTHING", 
    "_HIT_YAW_MIN_SMOOTHING", 
    "_NONE_PLAYER_ATTACK_REASON_TAG", 
    "absolute_import", 
    "i18n", 
    "math"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.ATTACK_REASON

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.ATTACK_REASON.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, attackReason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.ATTACK_REASON"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.ATTACK_REASON.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.ATTACK_REASON"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper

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

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.addIfNot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.getSetBitIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.getSetBitsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.hasAllBitsSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.hasAnyBitSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.isBitSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, bitIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.iterateInt64SetBitsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.iterateSetBitsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.removeIfHas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HIT_FLAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "HP_DAMAGE", 
    "IS_ALLAY", 
    "IS_BATTLE_CONSUMABLES", 
    "IS_BLOCKED", 
    "IS_CRITICAL", 
    "IS_HIGH_EXPLOSIVE", 
    "IS_NON_PLAYER_ATTACK_REASON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_HitData__attackReasonID", 
    "_HitData__attackerVehClassTag", 
    "_HitData__attackerVehName", 
    "_HitData__buildFlags", 
    "_HitData__critFlags", 
    "_HitData__critsCount", 
    "_HitData__damage", 
    "_HitData__friendlyFireMode", 
    "_HitData__hitFlags", 
    "_HitData__playerVehMaxHP", 
    "extend", 
    "getAttackerVehicleClassTag", 
    "getAttackerVehicleName", 
    "getCriticalFlags", 
    "getCritsCount", 
    "getDamage", 
    "getHitFlags", 
    "getPlayerVehicleMaxHP", 
    "isAttackerAlly", 
    "isBattleAbilityConsumable", 
    "isBattleConsumables", 
    "isBlocked", 
    "isCritical", 
    "isDamage", 
    "isFriendlyFire", 
    "isHighExplosive", 
    "isNonPlayerAttackReason"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData._HitData__buildFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (attackerID, damage, isAlly, isBlocked, critFlags, isHighExplosive, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.extend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.getAttackerVehicleClassTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.getAttackerVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.getCriticalFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.getCritsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.getDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.getHitFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.getPlayerVehicleMaxHP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isAttackerAlly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isBattleAbilityConsumable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isBattleConsumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isCritical

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isFriendlyFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isHighExplosive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isNonPlayerAttackReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1095, 
  "attribute_names": [
    "AIM_ZOOM", 
    "ATTACKREASON_ARTILLERYPROTECTION", 
    "ATTACKREASON_ARTILLERY_SECTOR", 
    "ATTACKREASON_BOMBERS", 
    "BATTLECOMMUNICATION_HINT_DESCRIPTION", 
    "BATTLECOMMUNICATION_HINT_PRESS", 
    "BATTLEENDWARNING_TEXT", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_W2GT_WARNING_GETTINGDATAERROR", 
    "BATTLEMESSENGER_W2GT_WARNING_NODATA", 
    "BATTLEPROGRESS_HINT_DESCRIPTION", 
    "BATTLEPROGRESS_HINT_NOBINDINGKEY", 
    "BATTLEPROGRESS_HINT_PRESS", 
    "BATTLE_NOTIFIER_LOSE", 
    "BATTLE_NOTIFIER_TIE", 
    "BATTLE_NOTIFIER_WIN", 
    "BOT_BOSS", 
    "BOT_ELITE", 
    "BURNOUT_HINT_ENGINEDAMAGED", 
    "BURNOUT_HINT_ENGINEDAMAGEWARNING", 
    "CHAT_EXAMPLE_AFFIRMATIVE", 
    "CHAT_EXAMPLE_ATTACK_ENEMY", 
    "CHAT_EXAMPLE_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_ATK", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_DEF", 
    "CHAT_EXAMPLE_ATTENTION_TO_CELL", 
    "CHAT_EXAMPLE_ATTENTION_TO_POSITION", 
    "CHAT_EXAMPLE_ENUM", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_EAST", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_WEST", 
    "CHAT_EXAMPLE_GOING_THERE", 
    "CHAT_EXAMPLE_HELP_ME", 
    "CHAT_EXAMPLE_HELP_ME_EX", 
    "CHAT_EXAMPLE_NEGATIVE", 
    "CHAT_EXAMPLE_OVERHEATED_GUN", 
    "CHAT_EXAMPLE_POSITIVE", 
    "CHAT_EXAMPLE_RELOADING_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_GUN", 
    "CHAT_EXAMPLE_RELOADING_READY", 
    "CHAT_EXAMPLE_RELOADING_READY_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_UNAVAILABLE", 
    "CHAT_EXAMPLE_SPG_AIM_AREA", 
    "CHAT_EXAMPLE_SUPPORTING_ALLY", 
    "CHAT_EXAMPLE_THANKS", 
    "CHAT_EXAMPLE_TURN_BACK", 
    "CHAT_SHORTCUTS_AFFIRMATIVE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ATTACKING_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_EMPTY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_RELOADING", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_CELL", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION_GRIDINFO", 
    "CHAT_SHORTCUTS_DEFENDING_BASE", 
    "CHAT_SHORTCUTS_DEFENDING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ENUM", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_EAST", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_WEST", 
    "CHAT_SHORTCUTS_GOING_THERE", 
    "CHAT_SHORTCUTS_GOING_THERE_GRIDINFO", 
    "CHAT_SHORTCUTS_HELP_ME", 
    "CHAT_SHORTCUTS_HELP_ME_EX", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_NEGATIVE", 
    "CHAT_SHORTCUTS_OVERHEATED_GUN", 
    "CHAT_SHORTCUTS_POSITIVE", 
    "CHAT_SHORTCUTS_RELOADING_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_GUN", 
    "CHAT_SHORTCUTS_RELOADING_READY", 
    "CHAT_SHORTCUTS_RELOADING_READY_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_UNAVAILABLE", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_EMPTY_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING_GRIDINFO", 
    "CHAT_SHORTCUTS_SUPPORTING_ALLY", 
    "CHAT_SHORTCUTS_THANKS", 
    "CHAT_SHORTCUTS_TURN_BACK", 
    "COLORSETTINGSTIPPANEL_BTNLABEL", 
    "COMMANDERCAM_HINT_DESCRIPTION", 
    "CONSUMABLES_PANEL_EQUIPMENT_COOLDOWNSECONDS", 
    "CONSUMABLES_PANEL_EQUIPMENT_TOOLTIP_EMPTY", 
    "COUNTRIBBONS_MULTISEPARATOR", 
    "CRUISE_CTRL_SPEEDMETRIC", 
    "DAMAGEINDICATOR_FRIENDLYFIRE_NODAMAGELABEL", 
    "DAMAGEINDICATOR_MULTIPLIER", 
    "DAMAGELOG_MULTIPLIER", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_CR", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_HE", 
    "DAMAGELOG_SHELLTYPE_HIGH_EXPLOSIVE", 
    "DAMAGELOG_SHELLTYPE_HOLLOW_CHARGE", 
    "DAMAGE_PANEL_CREW_COMMANDER_DESTROYED", 
    "DAMAGE_PANEL_CREW_COMMANDER_NORMAL", 
    "DAMAGE_PANEL_CREW_DRIVER_DESTROYED", 
    "DAMAGE_PANEL_CREW_DRIVER_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER1_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER2_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER1_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER2_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_NORMAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_NORMAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_NORMAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_ENGINE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_GUN_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_GUN_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_GUN_NORMAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_RADIO_NORMAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TRACK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_NORMAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_WHEEL_NORMAL", 
    "DANGER_ZONE_INDICATOR", 
    "DESTROYTIMER_LIFTOVER", 
    "DEVICES_AMMO_BAY", 
    "DEVICES_CHASSIS", 
    "DEVICES_ENGINE", 
    "DEVICES_FUEL_TANK", 
    "DEVICES_GUN", 
    "DEVICES_LEFT_TRACK", 
    "DEVICES_RADIO", 
    "DEVICES_RIGHT_TRACK", 
    "DEVICES_SURVEING_DEVICE", 
    "DEVICES_TRACK", 
    "DEVICES_TRACK_LEFT", 
    "DEVICES_TRACK_MAIN", 
    "DEVICES_TRACK_OUTER", 
    "DEVICES_TRACK_RIGHT", 
    "DEVICES_TURRET_ROTATOR", 
    "DEVICES_WHEEL", 
    "DEVMAPS_HINT_DESCRIPTION", 
    "DEVMAPS_HINT_PRESS", 
    "DEVMAPS_MAPINFO_INFO", 
    "DEVMAPS_MAPINFO_TEXT", 
    "DISTANCE_METERS", 
    "DYNAMICSQUAD_ALLY_ADD", 
    "DYNAMICSQUAD_ALLY_ANONYMIZED_CLAN", 
    "DYNAMICSQUAD_ALLY_ANONYMIZED_NOCLAN", 
    "DYNAMICSQUAD_ALLY_DISABLED", 
    "DYNAMICSQUAD_ALLY_RECEIVED", 
    "DYNAMICSQUAD_ALLY_WASSENT", 
    "DYNAMICSQUAD_ENEMY_ADD", 
    "DYNAMICSQUAD_ENEMY_DISABLED", 
    "DYNAMICSQUAD_ENEMY_RECEIVED", 
    "DYNAMICSQUAD_ENEMY_WASSENT", 
    "DYNAMICSQUAD_HINT_VOIPTOGGLEKEYLEFT", 
    "DYNAMICSQUAD_HINT_VOIPTOGGLEKEYRIGHT", 
    "DYNAMICSQUAD_INVITE", 
    "EFFICIENCYRIBBONS_AIRSTRIKEDMG", 
    "EFFICIENCYRIBBONS_ARMOR", 
    "EFFICIENCYRIBBONS_ARTILLERYDMG", 
    "EFFICIENCYRIBBONS_ASSISTBYABILITY", 
    "EFFICIENCYRIBBONS_ASSISTSPOT", 
    "EFFICIENCYRIBBONS_ASSISTSTUN", 
    "EFFICIENCYRIBBONS_ASSISTTRACK", 
    "EFFICIENCYRIBBONS_BERSERKER", 
    "EFFICIENCYRIBBONS_BONUSRIBBON", 
    "EFFICIENCYRIBBONS_BURN", 
    "EFFICIENCYRIBBONS_CANNONDMG", 
    "EFFICIENCYRIBBONS_CAPTURE", 
    "EFFICIENCYRIBBONS_CRITS", 
    "EFFICIENCYRIBBONS_DAMAGE", 
    "EFFICIENCYRIBBONS_DAMAGEBYBATTLESHIP", 
    "EFFICIENCYRIBBONS_DAMAGEBYDESTROYER", 
    "EFFICIENCYRIBBONS_DAMAGEBYMINEFIELD", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYCLINGBRANDER", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYCORRODINGSHOT", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYFIRECIRCLE", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYTHUNDERSTRIKE", 
    "EFFICIENCYRIBBONS_DEATHZONE", 
    "EFFICIENCYRIBBONS_DEFENCE", 
    "EFFICIENCYRIBBONS_DEFENDERBONUS", 
    "EFFICIENCYRIBBONS_DESTRUCTIBLEDAMAGED", 
    "EFFICIENCYRIBBONS_DESTRUCTIBLEDESTROYED", 
    "EFFICIENCYRIBBONS_DESTRUCTIBLESDEFENDED", 
    "EFFICIENCYRIBBONS_ENEMYSECTORCAPTURED", 
    "EFFICIENCYRIBBONS_ENUM", 
    "EFFICIENCYRIBBONS_FIREDAMAGEZONE", 
    "EFFICIENCYRIBBONS_HEALTHADDED", 
    "EFFICIENCYRIBBONS_HEROCKET", 
    "EFFICIENCYRIBBONS_KILL", 
    "EFFICIENCYRIBBONS_MINEFIELDZONE", 
    "EFFICIENCYRIBBONS_RAM", 
    "EFFICIENCYRIBBONS_RECEIVEDBURN", 
    "EFFICIENCYRIBBONS_RECEIVEDBYCLINGBRANDER", 
    "EFFICIENCYRIBBONS_RECEIVEDBYCORRODINGSHOT", 
    "EFFICIENCYRIBBONS_RECEIVEDBYFIRECIRCLE", 
    "EFFICIENCYRIBBONS_RECEIVEDBYMINEFIELD", 
    "EFFICIENCYRIBBONS_RECEIVEDBYSMOKE", 
    "EFFICIENCYRIBBONS_RECEIVEDBYTHUNDERSTRIKE", 
    "EFFICIENCYRIBBONS_RECEIVEDCRITS", 
    "EFFICIENCYRIBBONS_RECEIVEDDAMAGE", 
    "EFFICIENCYRIBBONS_RECEIVEDDMGBYSPAWNEDBOT", 
    "EFFICIENCYRIBBONS_RECEIVEDHEROCKET", 
    "EFFICIENCYRIBBONS_RECEIVEDRAM", 
    "EFFICIENCYRIBBONS_RECEIVEDWORLDCOLLISION", 
    "EFFICIENCYRIBBONS_SPAWNEDBOTDMG", 
    "EFFICIENCYRIBBONS_SPOTTED", 
    "EFFICIENCYRIBBONS_STATICDEATHZONE", 
    "EFFICIENCYRIBBONS_STUN", 
    "EFFICIENCYRIBBONS_VEHICLERECOVERY", 
    "EFFICIENCYRIBBONS_WORLDCOLLISION", 
    "EFFICIENCYRIBBONS_ZONEBLIZZARD", 
    "EFFICIENCYRIBBONS_ZONEFIRE", 
    "EFFICIENCYRIBBONS_ZONEFOG", 
    "EFFICIENCYRIBBONS_ZONERAIN", 
    "EFFICIENCYRIBBONS_ZONESANDSTORM", 
    "EFFICIENCYRIBBONS_ZONESMOKE", 
    "EFFICIENCYRIBBONS_ZONETORNADO", 
    "EPIC_PLAYERS_PANEL_STATE_HIDDEN_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_HIDDEN_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_HIDDEN_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_PLAYER_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_PLAYER_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_PLAYER_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_TANK_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_TANK_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_TANK_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_SHORT_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_SHORT_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_SHORT_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_TOGGLE_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_TOGGLE_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_TOGGLE_NOTE", 
    "FLAGNOTIFICATION_FLAGABSORBED", 
    "FLAGNOTIFICATION_FLAGCAPTURED", 
    "FLAGNOTIFICATION_FLAGDELIVERED", 
    "FLAGNOTIFICATION_FLAGINBASE", 
    "FLAGS_TIMER", 
    "FORTCONSUMABLES_TIMER_POSTFIX", 
    "GRILLE_STATUS_RELOAD", 
    "GRILLE_STATUS_SPEEDLIMIT", 
    "HELPSCREEN_HINT_DESCRIPTION", 
    "HELPSCREEN_HINT_PRESS", 
    "HELPSCREEN_MAPBOX_DESCRIPTION", 
    "HELPSCREEN_MAPBOX_PRESS", 
    "HELPSCREEN_PILLBOX_DESCRIPTION_ENTER", 
    "HELPSCREEN_PILLBOX_DESCRIPTION_EXITPILLBOX", 
    "HELPSCREEN_PILLBOX_DESCRIPTION_EXITSIEGE", 
    "HELPSCREEN_PILLBOX_NOBINDING", 
    "HELPSCREEN_PILLBOX_PRESS", 
    "HINT_NOBINDINGKEY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.chat_example

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.chat_shortcuts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Controls and Input

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.efficiencyribbons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.getRewardWindowBtnLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.getRewardWindowDescText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.getRewardWindowHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.getRewardWindowSubHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.siegeModeHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SimpleHitData__attackerID", 
    "_SimpleHitData__soundName", 
    "_SimpleHitData__yaw", 
    "extend", 
    "getAttackerID", 
    "getSoundName", 
    "getYaw"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData.extend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData.getAttackerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData.getSoundName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData.getYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data._HIT_YAW_MAX_SMOOTHING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6.26573201466

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.hit_direction_ctrl.hit_data._HIT_YAW_MIN_SMOOTHING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0174532925199

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData - **INHERITS** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.getHitFlags (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.getAttackerVehicleName (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.extend (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.getCriticalFlags (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.getAttackerVehicleClassTag (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isNonPlayerAttackReason (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.getCritsCount (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.getDamage (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isCritical (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData._HitData__buildFlags (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isFriendlyFire (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isBattleConsumables (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isAttackerAlly (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isBlocked (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isDamage (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.getPlayerVehicleMaxHP (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isBattleAbilityConsumable (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isHighExplosive (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.ATTACK_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.ATTACK_REASON - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.ATTACK_REASON.getIndex (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.ATTACK_REASON - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.ATTACK_REASON.getValue (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.getSetBitIndexes (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.getSetBitsCount (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.hasAllBitsSet (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.iterateInt64SetBitsIndexes (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.remove (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.add (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.isBitSet (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.removeIfHas (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.hasAnyBitSet (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.addIfNot (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.iterateSetBitsIndexes (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.efficiencyribbons (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.getRewardWindowBtnLabel (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.chat_shortcuts (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.getRewardWindowHeader (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.chat_example (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.getRewardWindowDescText (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.getRewardWindowSubHeader (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.siegeModeHint (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HIT_FLAGS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData.getAttackerID (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData.getSoundName (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData.extend (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData.getYaw (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data - **IMPORTS** -> math (Runtime module namespace reference)