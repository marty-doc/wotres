# grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator
- **Objects:** 105
- **Updated:** 2026-12-02 11:00:18

## Objects

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/ribbons_aggregator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "ATTACK_REASON", 
    "BattleReplay", 
    "DAMAGE_SOURCE", 
    "FEEDBACK_EVENT_ID", 
    "GRINCH_BATTLE_EFFICIENCY_TYPES", 
    "GrinchDamageRibbonsFactory", 
    "GrinchReceivedDamageRibbonsFactory", 
    "GrinchRibbonsAggregator", 
    "GrinchRibbonsAggregatorPlayer", 
    "RibbonsAggregator", 
    "_ACCUMULATED_RIBBON_TYPES", 
    "_AbilityAssistBlizzardRibbon", 
    "_AbilityAssistBuffRibbon", 
    "_AbilityAssistSonarRibbon", 
    "_AbstractGrinchRibbonsFactory", 
    "_BaseDefenderBonusRibbon", 
    "_BasePointsRibbon", 
    "_BlizzardDamageRibbon", 
    "_BlizzardReceivedDamageRibbon", 
    "_DEFAULT_RIBBONS_AGGREGATED_WITH_KILL", 
    "_DEFAULT_RIBBON_FACTORIES", 
    "_DartDamageRibbon", 
    "_DartReceivedDamageRibbon", 
    "_GRINCH_FEEDBACK_EVENT_TO_RIBBON_CLS_FACTORY", 
    "_GRINCH_RIBBON_TYPES_AGGREGATED_WITH_KILL_RIBBON", 
    "_MissileDamageReceivedRibbon", 
    "_MissileDamageRibbon", 
    "_PresentsDeliveryRibbon", 
    "_RageReceivedDamageRibbon", 
    "_RibbonClassFactory", 
    "_RibbonSingleClassFactory", 
    "_SingleVehicleDamageRibbon", 
    "_SnowstormDamageRibbon", 
    "_SonarAssistReceivedDamageRibbon", 
    "_SonarDamageRibbon", 
    "_SonarReceivedDamageRibbon", 
    "_TurretDamageRibbon", 
    "_TurretDestroyedRibbon", 
    "_baseRibbonFormatter", 
    "_destroyedTurretsRibbonFormatter", 
    "_formatCounter", 
    "_getVehicleData", 
    "_singleVehFormatterWithNoDmgSource", 
    "_singleVehRibbonFormatter", 
    "absolute_import", 
    "backport", 
    "createRibbonsAggregator", 
    "registerRibbonsFactory"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.ATTACK_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ABILITY_ASSIST_BLIZZARD", 
    "ABILITY_ASSIST_BUFF", 
    "ABILITY_ASSIST_SONAR", 
    "BASE_DEFENDER_BONUS", 
    "BLIZZARD_ABILITY", 
    "DART", 
    "MISSILE_DAMAGE", 
    "RAGE", 
    "REDIRECTED_DAMAGE", 
    "SLAVE_BOT_DAMAGED", 
    "SNOWSTORM", 
    "SONAR_ABILITY", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ATTACK_REASON", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.ATTACK_REASON._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.ATTACK_REASON"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.DAMAGE_SOURCE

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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.FEEDBACK_EVENT_ID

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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GRINCH_BATTLE_EFFICIENCY_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ABILITY_ASSIST_BLIZZARD", 
    "ABILITY_ASSIST_BUFF", 
    "ABILITY_ASSIST_SONAR", 
    "BASE_DEFENDER_BONUS", 
    "BLIZZARD_CAUSED_DAMAGE", 
    "DAMAGED_BY_BLIZZARD", 
    "DAMAGED_BY_DART", 
    "DAMAGED_BY_SNOWSTORM", 
    "DART_DAMAGE_CAUSED", 
    "MISSILE_DAMAGE_CAUSED", 
    "MISSILE_DAMAGE_RECEIVED", 
    "PRESENTS_DELIVERY", 
    "RAGE", 
    "SONAR_CAUSED_DAMAGE", 
    "SONAR_DAMAGE", 
    "TURRET_DEALT_DAMAGE", 
    "TURRET_DESTROYED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchDamageRibbonsFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ATTACK_REASONS", 
    "_DEFAULT_FACTORY"
  ], 
  "bases": [
    "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchReceivedDamageRibbonsFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ATTACK_REASONS", 
    "_DEFAULT_FACTORY"
  ], 
  "bases": [
    "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchRibbonsAggregator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "FEEDBACK_EVENT_TO_RIBBON_CLS_FACTORY", 
    "RIBBON_TYPES_AGGREGATED_WITH_KILL_RIBBON"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchRibbonsAggregatorPlayer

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
    "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchRibbonsAggregator"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchRibbonsAggregatorPlayer._aggregateRibbons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbons)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchRibbonsAggregatorPlayer"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchRibbonsAggregatorPlayer._onPlayerFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchRibbonsAggregatorPlayer"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator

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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__filterRibbons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbons)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__getSortedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbons)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__onRespawnBaseMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._aggregateRibbons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbons)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._onPerksChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, perkData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._onPlayerFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._onPostMortemSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noRespawnPossible, respawnAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.clearRibbonsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.getRibbon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.resetRibbonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.resume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBlizzardRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBlizzardRibbon.getFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBlizzardRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBlizzardRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBlizzardRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBuffRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBuffRibbon.getFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBuffRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBuffRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBuffRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistSonarRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistSonarRibbon.getFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistSonarRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistSonarRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistSonarRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ATTACK_REASONS", 
    "_getRibbonClass", 
    "getRibbonClass", 
    "registerAttackReasonRibbon"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory._getRibbonClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, reasonID, secondaryReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory.getRibbonClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory.registerAttackReasonRibbon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BaseDefenderBonusRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BaseDefenderBonusRibbon.getFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BaseDefenderBonusRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BaseDefenderBonusRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BaseDefenderBonusRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BasePointsRibbon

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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BasePointsRibbon._aggregate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BasePointsRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BasePointsRibbon.createFromFeedbackEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ribbonID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BasePointsRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BasePointsRibbon.getPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BasePointsRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardDamageRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardDamageRibbon.getFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardDamageRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardDamageRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardDamageRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardReceivedDamageRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardReceivedDamageRibbon.getFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardReceivedDamageRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardReceivedDamageRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardReceivedDamageRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartDamageRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartDamageRibbon.getFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartDamageRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartDamageRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartDamageRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartReceivedDamageRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartReceivedDamageRibbon.getFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartReceivedDamageRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartReceivedDamageRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartReceivedDamageRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageReceivedRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageReceivedRibbon.getFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageReceivedRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageReceivedRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageReceivedRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageRibbon.getFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._PresentsDeliveryRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._PresentsDeliveryRibbon.getFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._PresentsDeliveryRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._PresentsDeliveryRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._PresentsDeliveryRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RageReceivedDamageRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RageReceivedDamageRibbon.getFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RageReceivedDamageRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RageReceivedDamageRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RageReceivedDamageRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RibbonClassFactory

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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RibbonClassFactory.getRibbonClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RibbonClassFactory"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RibbonSingleClassFactory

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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RibbonSingleClassFactory.getRibbonClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RibbonSingleClassFactory"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleDamageRibbon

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

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleDamageRibbon._canAggregate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleDamageRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleDamageRibbon._extractExtraValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleDamageRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SnowstormDamageRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SnowstormDamageRibbon.getFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SnowstormDamageRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SnowstormDamageRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SnowstormDamageRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarAssistReceivedDamageRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarAssistReceivedDamageRibbon.getFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarAssistReceivedDamageRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarAssistReceivedDamageRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarAssistReceivedDamageRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarDamageRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarDamageRibbon.getFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarDamageRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarDamageRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarDamageRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarReceivedDamageRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarReceivedDamageRibbon.getFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarReceivedDamageRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarReceivedDamageRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarReceivedDamageRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDamageRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDamageRibbon.getFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDamageRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDamageRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDamageRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDestroyedRibbon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFormatter", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDestroyedRibbon.getFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDestroyedRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDestroyedRibbon.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDestroyedRibbon"
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._baseRibbonFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ribbon, arenaDP, updater)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._destroyedTurretsRibbonFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ribbon, arenaDP, updater)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._formatCounter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (counter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._getVehicleData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaDP, vehArenaID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._singleVehFormatterWithNoDmgSource

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ribbon, arenaDP, updater)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._singleVehRibbonFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ribbon, arenaDP, updater)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.createRibbonsAggregator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.registerRibbonsFactory

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardReceivedDamageRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardReceivedDamageRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardReceivedDamageRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardReceivedDamageRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardReceivedDamageRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.FEEDBACK_EVENT_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistSonarRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistSonarRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistSonarRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistSonarRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistSonarRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDestroyedRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDestroyedRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDestroyedRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDestroyedRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDestroyedRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarAssistReceivedDamageRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarAssistReceivedDamageRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarAssistReceivedDamageRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarAssistReceivedDamageRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarAssistReceivedDamageRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SnowstormDamageRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SnowstormDamageRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SnowstormDamageRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SnowstormDamageRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SnowstormDamageRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageReceivedRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageReceivedRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageReceivedRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageReceivedRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageReceivedRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RibbonSingleClassFactory - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RibbonSingleClassFactory - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RibbonSingleClassFactory.getRibbonClass (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchReceivedDamageRibbonsFactory - **INHERITS** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBuffRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBuffRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBuffRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBuffRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBuffRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartDamageRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartDamageRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartDamageRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartDamageRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartDamageRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._MissileDamageRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchRibbonsAggregatorPlayer - **INHERITS** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchRibbonsAggregator (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchRibbonsAggregatorPlayer - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchRibbonsAggregatorPlayer._aggregateRibbons (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchRibbonsAggregatorPlayer - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchRibbonsAggregatorPlayer._onPlayerFeedbackReceived (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GRINCH_BATTLE_EFFICIENCY_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDamageRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDamageRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDamageRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDamageRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._TurretDamageRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleDamageRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleDamageRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleDamageRibbon._extractExtraValue (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleDamageRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SingleVehicleDamageRibbon._canAggregate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchDamageRibbonsFactory - **INHERITS** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.suspend (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.resume (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._onPostMortemSwitched (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.stop (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__filterRibbons (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__getSortedList (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._onPlayerFeedbackReceived (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._aggregateRibbons (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._onPerksChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.getRibbon (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.clearRibbonsData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._onVehicleStateUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.start (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator.resetRibbonData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__onRespawnBaseMoving (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarReceivedDamageRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarReceivedDamageRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarReceivedDamageRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarReceivedDamageRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarReceivedDamageRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.DAMAGE_SOURCE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartReceivedDamageRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartReceivedDamageRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartReceivedDamageRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartReceivedDamageRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._DartReceivedDamageRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarDamageRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarDamageRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarDamageRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarDamageRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._SonarDamageRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.GrinchRibbonsAggregator - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._PresentsDeliveryRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._PresentsDeliveryRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._PresentsDeliveryRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._PresentsDeliveryRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._PresentsDeliveryRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BasePointsRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BasePointsRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BasePointsRibbon.getPoints (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BasePointsRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BasePointsRibbon._aggregate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BasePointsRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BasePointsRibbon.createFromFeedbackEvent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardDamageRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardDamageRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardDamageRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardDamageRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BlizzardDamageRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory.registerAttackReasonRibbon (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory.getRibbonClass (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbstractGrinchRibbonsFactory._getRibbonClass (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BaseDefenderBonusRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BaseDefenderBonusRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BaseDefenderBonusRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BaseDefenderBonusRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._BaseDefenderBonusRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RageReceivedDamageRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RageReceivedDamageRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RageReceivedDamageRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RageReceivedDamageRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RageReceivedDamageRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBlizzardRibbon - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBlizzardRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBlizzardRibbon.getFormatter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBlizzardRibbon - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._AbilityAssistBlizzardRibbon.getType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.ATTACK_REASON - **INHERITS** -> constants.ATTACK_REASON (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.ATTACK_REASON - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.ATTACK_REASON - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator.ATTACK_REASON._const_type (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RibbonClassFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RibbonClassFactory - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.ribbons_aggregator._RibbonClassFactory.getRibbonClass (Runtime class dictionary)