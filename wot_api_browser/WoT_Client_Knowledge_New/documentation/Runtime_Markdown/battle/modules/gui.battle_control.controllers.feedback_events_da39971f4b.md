# gui.battle_control.controllers.feedback_events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.feedback_events
- **Objects:** 128
- **Updated:** 2026-12-02 11:04:05

## Objects

### gui.battle_control.controllers.feedback_events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/feedback_events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "ATTACK_REASON", 
    "ATTACK_REASONS", 
    "BATTLE_LOG_SHELL_TYPES", 
    "BattleSummaryFeedbackEvent", 
    "DamageZoneType", 
    "NONE_SHELL_TYPE", 
    "PlayerFeedbackEvent", 
    "PostmortemSummaryEvent", 
    "ROLE_TYPE", 
    "ROLE_TYPE_TO_LABEL", 
    "_BATTLE_EVENT_TO_PLAYER_FEEDBACK_EVENT", 
    "_BET", 
    "_CritsExtra", 
    "_DamageExtra", 
    "_FET", 
    "_FeedbackEvent", 
    "_MultiStunExtra", 
    "_PLAYER_FEEDBACK_EXTRA_DATA_CONVERTERS", 
    "_VisibilityExtra", 
    "_getShellType", 
    "_logger", 
    "_unpackCrits", 
    "_unpackDamage", 
    "_unpackInteger", 
    "_unpackMultiStun", 
    "_unpackVisibility", 
    "absolute_import", 
    "logging"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events.ATTACK_REASON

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events.ATTACK_REASON.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, attackReason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events.ATTACK_REASON"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events.ATTACK_REASON.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events.ATTACK_REASON"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "ARMOR_PIERCING", 
    "ARMOR_PIERCING_CR", 
    "ARMOR_PIERCING_HE", 
    "HE_LEGACY_NO_STUN", 
    "HE_LEGACY_STUN", 
    "HE_MODERN", 
    "HOLLOW_CHARGE", 
    "SMOKE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getIndex", 
    "getShellType", 
    "getType"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, shellDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES.getShellType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, shellDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_BattleSummaryFeedbackEvent__blockedDamage", 
    "_BattleSummaryFeedbackEvent__damage", 
    "_BattleSummaryFeedbackEvent__radioAssistDamage", 
    "_BattleSummaryFeedbackEvent__stunAssist", 
    "_BattleSummaryFeedbackEvent__trackAssistDamage", 
    "fromDict", 
    "getTotalAssistDamage", 
    "getTotalBlockedDamage", 
    "getTotalDamage", 
    "getTotalStunDamage"
  ], 
  "bases": [
    "gui.battle_control.controllers.feedback_events._FeedbackEvent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent.fromDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent.getTotalAssistDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent.getTotalBlockedDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent.getTotalDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent.getTotalStunDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events.DamageZoneType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  FIRE_DAMAGE_ZONE

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "FIRE_DAMAGE_ZONE", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events.DamageZoneType.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

(self: handle) -> str

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.feedback_events.DamageZoneType"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events.NONE_SHELL_TYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

127

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_PlayerFeedbackEvent__attackReasonID", 
    "_PlayerFeedbackEvent__battleEventType", 
    "_PlayerFeedbackEvent__count", 
    "_PlayerFeedbackEvent__extra", 
    "_PlayerFeedbackEvent__isBurst", 
    "_PlayerFeedbackEvent__role", 
    "_PlayerFeedbackEvent__targetID", 
    "fromDict", 
    "getBattleEventType", 
    "getCount", 
    "getExtra", 
    "getRole", 
    "getTargetID"
  ], 
  "bases": [
    "gui.battle_control.controllers.feedback_events._FeedbackEvent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent.fromDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent.getBattleEventType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent.getExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent.getRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent.getTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events.PostmortemSummaryEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_PostmortemSummaryEvent__deathReasonID", 
    "_PostmortemSummaryEvent__killerID", 
    "fromDict", 
    "getDeathReasonID", 
    "getKillerID"
  ], 
  "bases": [
    "gui.battle_control.controllers.feedback_events._FeedbackEvent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events.PostmortemSummaryEvent.fromDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events.PostmortemSummaryEvent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events.PostmortemSummaryEvent.getDeathReasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events.PostmortemSummaryEvent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events.PostmortemSummaryEvent.getKillerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events.PostmortemSummaryEvent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events.ROLE_TYPE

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._BET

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._BET.packCrits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._BET"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._BET.packDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._BET"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._BET.packVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isVisible, isDirect, isRoleAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._BET"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._BET.unpackAttackReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._BET"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._BET.unpackCrits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedCrits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._BET"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._BET.unpackDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._BET"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._BET.unpackEntityDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._BET"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.feedback_events._BET.unpackVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedVisibility)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._BET"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._CritsExtra

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_CritsExtra__attackReasonExtID", 
    "_CritsExtra__attackReasonID", 
    "_CritsExtra__attackerMechanicShotMode", 
    "_CritsExtra__critsCount", 
    "_CritsExtra__isAutoShoot", 
    "_CritsExtra__isShellGold", 
    "_CritsExtra__secondaryAttackReasonID", 
    "_CritsExtra__shellType", 
    "getAttackerMechanicShotMode", 
    "getCritsCount", 
    "getShellType", 
    "isArtilleryEq", 
    "isAttackReason", 
    "isAutoShoot", 
    "isBattleshipStrike", 
    "isBerserker", 
    "isBomberEq", 
    "isBombers", 
    "isClingBrander", 
    "isClingBranderRam", 
    "isCorrodingShot", 
    "isDamagingSmoke", 
    "isDeathZone", 
    "isDestroyerStrike", 
    "isFire", 
    "isFireCircle", 
    "isFireDamageZone", 
    "isFortArtilleryEq", 
    "isMinefield", 
    "isMinefieldZone", 
    "isProtectionZone", 
    "isRam", 
    "isSecondaryAttackReason", 
    "isShellGold", 
    "isShot", 
    "isStaticDeathZone", 
    "isThunderStrike", 
    "isWorldCollision"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._CritsExtra.getAttackerMechanicShotMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._CritsExtra.getCritsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._CritsExtra.getShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._CritsExtra.isArtilleryEq

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._CritsExtra.isAttackReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackReason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._CritsExtra.isAutoShoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._CritsExtra.isBattleshipStrike

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._CritsExtra.isBerserker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._CritsExtra.isBomberEq

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._CritsExtra.isBombers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._CritsExtra.isClingBrander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._CritsExtra.isClingBranderRam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._CritsExtra.isCorrodingShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._CritsExtra.isDamagingSmoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._CritsExtra.isDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._CritsExtra.isDestroyerStrike

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._CritsExtra.isFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._CritsExtra.isFireCircle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._CritsExtra.isFireDamageZone

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._CritsExtra.isFortArtilleryEq

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._CritsExtra.isMinefield

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._CritsExtra.isMinefieldZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._CritsExtra.isProtectionZone

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._CritsExtra.isRam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._CritsExtra.isSecondaryAttackReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackReason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._CritsExtra.isShellGold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._CritsExtra.isShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._CritsExtra.isStaticDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._CritsExtra.isThunderStrike

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._CritsExtra.isWorldCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._CritsExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._DamageExtra

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "_DamageExtra__attackReasonExtID", 
    "_DamageExtra__attackReasonID", 
    "_DamageExtra__attackerMechanicShotMode", 
    "_DamageExtra__damage", 
    "_DamageExtra__isAutoShoot", 
    "_DamageExtra__isBurst", 
    "_DamageExtra__isRoleAction", 
    "_DamageExtra__isShellGold", 
    "_DamageExtra__secondaryAttackReasonID", 
    "_DamageExtra__shellType", 
    "getAttackReasonID", 
    "getAttackerMechanicShotMode", 
    "getDamage", 
    "getSecondaryAttackReasonID", 
    "getShellType", 
    "isArtilleryEq", 
    "isAttackReason", 
    "isAutoShoot", 
    "isBattleshipStrike", 
    "isBerserker", 
    "isBomberEq", 
    "isBombers", 
    "isBurst", 
    "isClingBrander", 
    "isClingBranderRam", 
    "isCorrodingShot", 
    "isDamagingSmoke", 
    "isDeathZone", 
    "isDestroyerStrike", 
    "isFire", 
    "isFireCircle", 
    "isFireDamageZone", 
    "isFortArtilleryEq", 
    "isHERocket", 
    "isMineField", 
    "isMinefield", 
    "isMinefieldZone", 
    "isNone", 
    "isProtectionZone", 
    "isRam", 
    "isRoleAction", 
    "isSecondaryAttackReason", 
    "isShellGold", 
    "isShot", 
    "isSpawnedBotExplosion", 
    "isSpawnedBotRam", 
    "isStaticDeathZone", 
    "isThunderStrike", 
    "isWorldCollision"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.getAttackReasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.getAttackerMechanicShotMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.feedback_events._DamageExtra.getDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.getSecondaryAttackReasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.getShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Ballistics and Shells, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.feedback_events._DamageExtra.isArtilleryEq

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.feedback_events._DamageExtra.isAttackReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackReason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.isAutoShoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.isBattleshipStrike

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.isBerserker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.isBomberEq

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.isBombers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.isBurst

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.isClingBrander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.isClingBranderRam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.isCorrodingShot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.isDamagingSmoke

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.feedback_events._DamageExtra.isDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.isDestroyerStrike

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.isFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.isFireCircle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.isFireDamageZone

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.isFortArtilleryEq

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.feedback_events._DamageExtra.isHERocket

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.isMineField

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.isMinefield

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.isMinefieldZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.isNone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.isProtectionZone

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Armor and Protection, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.feedback_events._DamageExtra.isRam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.isRoleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.isSecondaryAttackReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackReason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.isShellGold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Ballistics and Shells, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.feedback_events._DamageExtra.isShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.isSpawnedBotExplosion

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.feedback_events._DamageExtra.isSpawnedBotRam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.isStaticDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.isThunderStrike

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._DamageExtra.isWorldCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._DamageExtra"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._FET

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._FeedbackEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_FeedbackEvent__eventType", 
    "fromDict", 
    "getType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._FeedbackEvent.fromDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._FeedbackEvent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._FeedbackEvent.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._FeedbackEvent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._MultiStunExtra

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_MultiStunExtra__isRoleAction", 
    "_MultiStunExtra__targetsAmount", 
    "getTargetsAmount", 
    "isRoleAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._MultiStunExtra.getTargetsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._MultiStunExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._MultiStunExtra.isRoleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._MultiStunExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._VisibilityExtra

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_VisibilityExtra__isDirect", 
    "_VisibilityExtra__isRoleAction", 
    "_VisibilityExtra__isVisible", 
    "isDirect", 
    "isRoleAction", 
    "isVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._VisibilityExtra.isDirect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._VisibilityExtra"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._VisibilityExtra.isRoleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._VisibilityExtra"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._VisibilityExtra.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.feedback_events._VisibilityExtra"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._getShellType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (shellTypeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._logger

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._unpackCrits

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (packedData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._unpackDamage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (packedData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.feedback_events._unpackInteger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (packedData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._unpackMultiStun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (packedData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.feedback_events._unpackVisibility

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (packedData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

## Relationships

- gui.battle_control.controllers.feedback_events - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.feedback_events.PostmortemSummaryEvent - **INHERITS** -> gui.battle_control.controllers.feedback_events._FeedbackEvent (Runtime class __bases__)
- gui.battle_control.controllers.feedback_events.PostmortemSummaryEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events.PostmortemSummaryEvent.fromDict (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.PostmortemSummaryEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events.PostmortemSummaryEvent.getKillerID (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.PostmortemSummaryEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events.PostmortemSummaryEvent.getDeathReasonID (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._BET - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._BET.packCrits (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._BET - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._BET.packDamage (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._BET - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._BET.unpackEntityDamage (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._BET - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._BET.unpackCrits (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._BET - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._BET.unpackAttackReason (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._BET - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._BET.unpackVisibility (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._BET - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._BET.unpackDamage (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._BET - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._BET.packVisibility (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES.getShellType (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES.getType (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES.getIndex (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events.BATTLE_LOG_SHELL_TYPES._member_type_ (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._FeedbackEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.feedback_events._FeedbackEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._FeedbackEvent.fromDict (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._FeedbackEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._FeedbackEvent.getType (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.DamageZoneType - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- gui.battle_control.controllers.feedback_events.DamageZoneType - **DECLARES_PROPERTY** -> gui.battle_control.controllers.feedback_events.DamageZoneType.name (Runtime property descriptor)
- gui.battle_control.controllers.feedback_events._CritsExtra - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.getShellType (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.isFortArtilleryEq (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.isRam (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.isDeathZone (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.getAttackerMechanicShotMode (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.isAttackReason (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.isThunderStrike (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.isMinefieldZone (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.isShot (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.isProtectionZone (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.isBombers (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.isWorldCollision (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.isDamagingSmoke (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.isBattleshipStrike (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.isAutoShoot (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.isBerserker (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.isClingBrander (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.isMinefield (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.getCritsCount (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.isCorrodingShot (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.isClingBranderRam (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.isStaticDeathZone (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.isFire (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.isDestroyerStrike (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.isBomberEq (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.isSecondaryAttackReason (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.isShellGold (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.isFireCircle (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.isArtilleryEq (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._CritsExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._CritsExtra.isFireDamageZone (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.getDamage (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.getShellType (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isFortArtilleryEq (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.getAttackReasonID (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isRam (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isDeathZone (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isNone (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.getAttackerMechanicShotMode (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isAttackReason (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isThunderStrike (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isMinefieldZone (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isShot (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isSpawnedBotExplosion (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isProtectionZone (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isBombers (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isMineField (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isWorldCollision (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isDamagingSmoke (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isBattleshipStrike (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isAutoShoot (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isBerserker (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isClingBrander (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isMinefield (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isFireDamageZone (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isCorrodingShot (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isClingBranderRam (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isStaticDeathZone (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isFire (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.getSecondaryAttackReasonID (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isDestroyerStrike (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isBomberEq (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isSpawnedBotRam (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isRoleAction (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isSecondaryAttackReason (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isShellGold (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isBurst (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isFireCircle (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isArtilleryEq (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._DamageExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._DamageExtra.isHERocket (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent - **INHERITS** -> gui.battle_control.controllers.feedback_events._FeedbackEvent (Runtime class __bases__)
- gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent.getTargetID (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent.getBattleEventType (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent.getExtra (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent.fromDict (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent.getCount (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events.PlayerFeedbackEvent.getRole (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.ATTACK_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.feedback_events.ATTACK_REASON - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events.ATTACK_REASON.getIndex (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.ATTACK_REASON - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events.ATTACK_REASON.getValue (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent - **INHERITS** -> gui.battle_control.controllers.feedback_events._FeedbackEvent (Runtime class __bases__)
- gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent.getTotalAssistDamage (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent.getTotalDamage (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent.fromDict (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent.getTotalBlockedDamage (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events.BattleSummaryFeedbackEvent.getTotalStunDamage (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._FET - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.feedback_events._VisibilityExtra - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.feedback_events._VisibilityExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._VisibilityExtra.isVisible (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._VisibilityExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._VisibilityExtra.isRoleAction (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._VisibilityExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._VisibilityExtra.isDirect (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._MultiStunExtra - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.feedback_events._MultiStunExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._MultiStunExtra.isRoleAction (Runtime class dictionary)
- gui.battle_control.controllers.feedback_events._MultiStunExtra - **DECLARES_METHOD** -> gui.battle_control.controllers.feedback_events._MultiStunExtra.getTargetsAmount (Runtime class dictionary)