# helpers.EffectsList

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Visual Effects
- **Identifier:** REPL://module/helpers.EffectsList
- **Objects:** 262
- **Updated:** 2026-12-02 11:18:11

## Objects

### helpers.EffectsList

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/EffectsList.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 92, 
  "attribute_names": [
    "AnimationSequence", 
    "BigWorld", 
    "COLOR_WHITE", 
    "DecalMap", 
    "EFFECT_DELETE_REASON", 
    "EPIC_CONSTS", 
    "EffectsList", 
    "EffectsListPlayer", 
    "EffectsTimeLine", 
    "EffectsTimeLinePrereqs", 
    "Enum", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "IS_EDITOR", 
    "ImpactNames", 
    "KeyPoint", 
    "Math", 
    "PixieBG", 
    "RespawnDestroyEffect", 
    "SoftException", 
    "SoundGroups", 
    "SoundStartParam", 
    "SpecialKeyPointNames", 
    "WWISE", 
    "_ALLOW_DYNAMIC_LIGHTS", 
    "_AnimationEffectDesc", 
    "_AutoShootTracerSoundEffectDesc", 
    "_BaseSoundEvent", 
    "_CollisionDamageSoundEffectDesc", 
    "_CollisionSoundEffectDesc", 
    "_DecalEffectDesc", 
    "_DestructionSoundEffectDesc", 
    "_EffectDesc", 
    "_FlashBangEffectDesc", 
    "_FriendlyFlashBangEffectDesc", 
    "_LifetimeSoundEffectDesc", 
    "_LightEffectDesc", 
    "_ModelEffectDesc", 
    "_NodeSoundEffectDesc", 
    "_NodeWithLocal", 
    "_PixieEffectDesc", 
    "_PostProcessEffectDesc", 
    "_ShockWaveEffectDesc", 
    "_ShotSoundEffectDesc", 
    "_SoundEffectDesc", 
    "_StopEmissionEffectDesc", 
    "_TracerDelaySound", 
    "_TracerDelaySoundState", 
    "_TracerSoundEffectDesc", 
    "_VisibilityEffectDesc", 
    "_createEffectDesc", 
    "_effectDescFactory", 
    "_effectDescTypeToKey", 
    "_findTargetModel", 
    "_findTargetNode", 
    "_findTargetNodeSafe", 
    "_getDamageSize", 
    "_getDynCollisionTransformProvider", 
    "_getHitPoint", 
    "_getSurfaceAlignedTransform", 
    "_isPyModel", 
    "_isVehiclePresent", 
    "_logger", 
    "_raiseWrongConfig", 
    "absolute_import", 
    "dependency", 
    "division", 
    "effectsFromSection", 
    "getGunSoundObject", 
    "getGunSoundObjectDistance", 
    "helpers", 
    "intern", 
    "logging", 
    "material_kinds", 
    "namedtuple", 
    "partial", 
    "random", 
    "reflectedNamedTuple", 
    "reload", 
    "viewitems", 
    "viewvalues", 
    "xrange"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EFFECT_DELETE_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "FORCE_DELETE", 
    "KEEP_POSTEFFECTS", 
    "LIST_DESTRUCTION", 
    "REACHED_END_KEY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EFFECT_DELETE_REASON._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.EFFECT_DELETE_REASON"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EPIC_CONSTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 74, 
  "attribute_names": [
    "BASE_NEGATIVE_STATE", 
    "BASE_NEUTRAL_STATE", 
    "BASE_POSITIVE_STATE", 
    "BATTLE_LOST", 
    "BATTLE_WON", 
    "BAYONET_MESSAGE_ATK", 
    "BAYONET_MESSAGE_DEF", 
    "BOMBING_WARNING", 
    "DEFENDERS_REINFORCED_ATK", 
    "DEFENDERS_REINFORCED_DEF", 
    "HQ_BATTLE_START_ATK", 
    "HQ_BATTLE_START_DEF", 
    "HQ_DESTROYED_ATK", 
    "HQ_DESTROYED_DEF", 
    "LANE_1", 
    "LANE_2", 
    "LANE_3", 
    "MSG_HQ_ATTACK_ATK", 
    "MSG_HQ_ATTACK_DEF", 
    "MSG_OBJECTIVE_BASE_ATK", 
    "MSG_OBJECTIVE_BASE_DEF", 
    "MSG_OBJECTIVE_HQ_ATK", 
    "MSG_OBJECTIVE_HQ_DEF", 
    "MSG_OVERTIME", 
    "MSG_ZONE_CONTESTED_ATK", 
    "MSG_ZONE_CONTESTED_DEF", 
    "OTHERZONE_TRANSITION_ATK", 
    "OTHERZONE_TRANSITION_DEF", 
    "PLAYER_LANE_LIMIT_REACHED", 
    "PRIMARY_BASE_MISSION", 
    "PRIMARY_EMPTY_MISSION", 
    "PRIMARY_HQ_MISSION", 
    "PRIMARY_REGROUP_MISSION", 
    "PRIMARY_WAYPOINT_MISSION", 
    "PROTECTION_ZONE_WARNING", 
    "RANK_MESSAGE", 
    "RECOVERY_ACTIVE", 
    "RECOVERY_AVAILABLE", 
    "RECOVERY_BLOCKED", 
    "RECOVERY_CANCELED", 
    "RECOVERY_UNAVAILABLE", 
    "RESUPPLY_BLOCKED", 
    "RESUPPLY_FULL", 
    "RESUPPLY_READY", 
    "SECTOR_BOMBING", 
    "SECTOR_CAPTURED", 
    "SECTOR_CLOSED", 
    "SECTOR_CLOSING", 
    "SECTOR_FIGHTING", 
    "SELECTED_UI_MODE", 
    "SPECIFIC_TIME", 
    "SPECIFIC_TIME_POSITIVE", 
    "SPECTATOR_MODE_DEATHCAM", 
    "SPECTATOR_MODE_FOLLOW", 
    "SPECTATOR_MODE_FREECAM", 
    "SPECTATOR_VIEW_STATES", 
    "SPG_LIMIT_REACHED", 
    "TARGET_BASE", 
    "TARGET_HQ", 
    "TARGET_NONE", 
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER", 
    "TOP_RANK", 
    "UI_MODE_ATTACKER", 
    "UI_MODE_DEFENDER", 
    "ZONE_DEATH_TIMER_DELAY", 
    "ZONE_TRANSITION_ATK", 
    "ZONE_TRANSITION_DEF", 
    "ZONE_TRANSITION_MESSAGE_ATK", 
    "ZONE_TRANSITION_MESSAGE_DEF"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsList

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_EffectsList__effectDescList", 
    "attachTo", 
    "descriptors", 
    "detachAllFrom", 
    "detachFrom", 
    "prerequisites", 
    "reattachTo", 
    "relatedEffects"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsList.attachTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.EffectsList"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsList.descriptors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.EffectsList"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### helpers.EffectsList.EffectsList.detachAllFrom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.EffectsList"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsList.detachFrom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.EffectsList"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsList.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.EffectsList"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsList.reattachTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.EffectsList"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsListPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_EffectsListPlayer__getKeyPointIdx", 
    "_EffectsListPlayer__isNeedToPlay", 
    "_EffectsListPlayer__playKeyPoint", 
    "activeEffects", 
    "clear", 
    "clearInProgress", 
    "effectsList", 
    "isPlaying", 
    "keyOff", 
    "play", 
    "reattachTo", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.EffectsListPlayer"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsListPlayer._EffectsListPlayer__isNeedToPlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, waitForKeyOff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.EffectsListPlayer"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsListPlayer._EffectsListPlayer__playKeyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.EffectsListPlayer"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsListPlayer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.EffectsListPlayer"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsListPlayer.effectsList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.EffectsListPlayer"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsListPlayer.isPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.EffectsListPlayer"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsListPlayer.keyOff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.EffectsListPlayer"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsListPlayer.play

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.EffectsListPlayer"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsListPlayer.reattachTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.EffectsListPlayer"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsListPlayer.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.EffectsListPlayer"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsTimeLine

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

EffectsTimeLine(keyPoints, effectsList)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "effectsList", 
    "keyPoints"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsTimeLine._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.EffectsTimeLine"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsTimeLine._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new EffectsTimeLine object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.EffectsTimeLine"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsTimeLine._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new EffectsTimeLine object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.EffectsTimeLine"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsTimeLine.effectsList

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.EffectsTimeLine"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsTimeLine.keyPoints

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.EffectsTimeLine"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsTimeLinePrereqs

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

EffectsTimeLinePrereqs(keyPoints, effectsList, prereqs)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "effectsList", 
    "keyPoints", 
    "prereqs"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsTimeLinePrereqs._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.EffectsTimeLinePrereqs"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsTimeLinePrereqs._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new EffectsTimeLinePrereqs object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.EffectsTimeLinePrereqs"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsTimeLinePrereqs._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new EffectsTimeLinePrereqs object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.EffectsTimeLinePrereqs"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsTimeLinePrereqs.effectsList

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.EffectsTimeLinePrereqs"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsTimeLinePrereqs.keyPoints

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.EffectsTimeLinePrereqs"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.EffectsTimeLinePrereqs.prereqs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.EffectsTimeLinePrereqs"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.Enum"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.Enum"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.EffectsList.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.EffectsList.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### helpers.EffectsList.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### helpers.EffectsList.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.EffectsList.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.EffectsList.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.EffectsList.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.EffectsList.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.EffectsList.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.EffectsList.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.EffectsList.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### helpers.EffectsList.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### helpers.EffectsList.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### helpers.EffectsList.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.EffectsList.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### helpers.EffectsList.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.EffectsList.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### helpers.EffectsList.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### helpers.EffectsList.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.EffectsList.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### helpers.EffectsList.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.EffectsList.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### helpers.EffectsList.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### helpers.EffectsList.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### helpers.EffectsList.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.EffectsList.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.EffectsList.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### helpers.EffectsList.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.EffectsList.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### helpers.EffectsList.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.EffectsList.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### helpers.EffectsList.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### helpers.EffectsList.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### helpers.EffectsList.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### helpers.EffectsList.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### helpers.EffectsList.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### helpers.EffectsList.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### helpers.EffectsList.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### helpers.EffectsList.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### helpers.EffectsList.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### helpers.EffectsList.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.ImpactNames

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ImpactNames(impactNPC_PC, impactPC_NPC, impactNPC_NPC, impactFNPC_PC)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "impactFNPC_PC", 
    "impactNPC_NPC", 
    "impactNPC_PC", 
    "impactPC_NPC"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.ImpactNames._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ImpactNames"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.ImpactNames._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ImpactNames object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ImpactNames"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.ImpactNames._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ImpactNames object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.ImpactNames"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.ImpactNames.impactFNPC_PC

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.ImpactNames"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.ImpactNames.impactNPC_NPC

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.ImpactNames"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.ImpactNames.impactNPC_PC

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.ImpactNames"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.ImpactNames.impactPC_NPC

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.ImpactNames"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.KeyPoint

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

KeyPoint(name, time)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "name", 
    "time"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.KeyPoint._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.KeyPoint"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.KeyPoint._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new KeyPoint object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.KeyPoint"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.KeyPoint._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new KeyPoint object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.KeyPoint"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.KeyPoint.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.KeyPoint"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.KeyPoint.time

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.KeyPoint"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.PixieBG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_PixieBG__callback", 
    "_PixieBG__data", 
    "_PixieBG__loader", 
    "clear", 
    "destroy", 
    "enablePixie", 
    "force", 
    "name", 
    "onLoad", 
    "onPixieLoaded", 
    "pixie", 
    "scale", 
    "stopEmission", 
    "stopLoading"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.PixieBG.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.PixieBG"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.PixieBG.destroy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.PixieBG"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### helpers.EffectsList.PixieBG.enablePixie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (pixie, turnOn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.PixieBG"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.PixieBG.force

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, force)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.PixieBG"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.PixieBG.onLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (pixieBGRef, newPixie)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.PixieBG"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.PixieBG.onPixieLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newPixie)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.PixieBG"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.PixieBG.scale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.PixieBG"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.PixieBG.stopEmission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.PixieBG"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### helpers.EffectsList.PixieBG.stopLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.PixieBG"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.RespawnDestroyEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_RespawnDestroyEffect__playDestroyEffect", 
    "play"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### helpers.EffectsList.RespawnDestroyEffect._RespawnDestroyEffect__playDestroyEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, entity, effects)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.RespawnDestroyEffect"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### helpers.EffectsList.RespawnDestroyEffect.play

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle_id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.RespawnDestroyEffect"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### helpers.EffectsList.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### helpers.EffectsList.SoundStartParam

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SoundStartParam(name, value)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList.SoundStartParam._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.SoundStartParam"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList.SoundStartParam._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SoundStartParam object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.SoundStartParam"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList.SoundStartParam._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SoundStartParam object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList.SoundStartParam"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList.SoundStartParam.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.SoundStartParam"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList.SoundStartParam.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.SoundStartParam"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList.SpecialKeyPointNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "END", 
    "START", 
    "STATIC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList._ALLOW_DYNAMIC_LIGHTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList._AnimationEffectDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "TYPE", 
    "_name", 
    "create", 
    "delete"
  ], 
  "bases": [
    "helpers.EffectsList._EffectDesc"
  ]
}

**Additional Topics:** Animation, Equipment and Consumables

### helpers.EffectsList._AnimationEffectDesc.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, effects, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._AnimationEffectDesc"
}

**Additional Topics:** Animation, Equipment and Consumables

### helpers.EffectsList._AnimationEffectDesc.delete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elem, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._AnimationEffectDesc"
}

**Additional Topics:** Animation, Equipment and Consumables

### helpers.EffectsList._AutoShootTracerSoundEffectDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "TYPE", 
    "_AutoShootTracerSoundEffectDesc__sessionProvider", 
    "_canCreateSoundObject"
  ], 
  "bases": [
    "helpers.EffectsList._TracerSoundEffectDesc"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList._AutoShootTracerSoundEffectDesc._canCreateSoundObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._AutoShootTracerSoundEffectDesc"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList._BaseSoundEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_getName", 
    "_isPlayer", 
    "_makeElem", 
    "_parameters", 
    "_register", 
    "_soundName", 
    "delete", 
    "prerequisites", 
    "reattach"
  ], 
  "bases": [
    "helpers.EffectsList._EffectDesc"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### helpers.EffectsList._BaseSoundEvent._getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._BaseSoundEvent"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### helpers.EffectsList._BaseSoundEvent._isPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._BaseSoundEvent"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### helpers.EffectsList._BaseSoundEvent._makeElem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, node, sound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._BaseSoundEvent"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### helpers.EffectsList._BaseSoundEvent._register

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._BaseSoundEvent"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### helpers.EffectsList._BaseSoundEvent.delete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elem, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._BaseSoundEvent"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### helpers.EffectsList._BaseSoundEvent.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._BaseSoundEvent"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### helpers.EffectsList._BaseSoundEvent.reattach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elem, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._BaseSoundEvent"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### helpers.EffectsList._CollisionDamageSoundEffectDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "TYPE", 
    "create"
  ], 
  "bases": [
    "helpers.EffectsList._BaseSoundEvent"
  ]
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Equipment and Consumables

### helpers.EffectsList._CollisionDamageSoundEffectDesc.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, effects, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._CollisionDamageSoundEffectDesc"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Equipment and Consumables

### helpers.EffectsList._CollisionSoundEffectDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "TYPE", 
    "_CollisionSoundEffectDesc__parceNames", 
    "_getName", 
    "create"
  ], 
  "bases": [
    "helpers.EffectsList._BaseSoundEvent"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList._CollisionSoundEffectDesc._CollisionSoundEffectDesc__parceNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._CollisionSoundEffectDesc"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList._CollisionSoundEffectDesc._getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._CollisionSoundEffectDesc"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList._CollisionSoundEffectDesc.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, effects, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._CollisionSoundEffectDesc"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList._DecalEffectDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "TYPE", 
    "_bumpTexName", 
    "_groupName", 
    "_ignoreAlbedo", 
    "_randomYaw", 
    "_size", 
    "_smTexName", 
    "_texName", 
    "_variation", 
    "create", 
    "delete"
  ], 
  "bases": [
    "helpers.EffectsList._EffectDesc"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### helpers.EffectsList._DecalEffectDesc.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, effects, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._DecalEffectDesc"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### helpers.EffectsList._DecalEffectDesc.delete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elem, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._DecalEffectDesc"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### helpers.EffectsList._DestructionSoundEffectDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "TYPE", 
    "_DestructionSoundEffectDesc__readParameters", 
    "create"
  ], 
  "bases": [
    "helpers.EffectsList._BaseSoundEvent"
  ]
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Equipment and Consumables

### helpers.EffectsList._DestructionSoundEffectDesc._DestructionSoundEffectDesc__readParameters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._DestructionSoundEffectDesc"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Equipment and Consumables

### helpers.EffectsList._DestructionSoundEffectDesc.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, effects, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._DestructionSoundEffectDesc"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Equipment and Consumables

### helpers.EffectsList._EffectDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_nodeName", 
    "create", 
    "delete", 
    "duration", 
    "endKey", 
    "prerequisites", 
    "reattach", 
    "startKey"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList._EffectDesc.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, effects, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._EffectDesc"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList._EffectDesc.delete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elem, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._EffectDesc"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList._EffectDesc.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._EffectDesc"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList._EffectDesc.reattach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elem, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._EffectDesc"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList._FlashBangEffectDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "TYPE", 
    "_FlashBangEffectDesc__clbackId", 
    "_FlashBangEffectDesc__fba", 
    "_FlashBangEffectDesc__removeMe", 
    "_FlashBangEffectDesc__sessionProvider", 
    "_duration", 
    "_isMarkedForPlay", 
    "_keyframes", 
    "create", 
    "delete", 
    "prerequisites", 
    "renderSettings"
  ], 
  "bases": [
    "helpers.EffectsList._EffectDesc"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### helpers.EffectsList._FlashBangEffectDesc._FlashBangEffectDesc__removeMe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._FlashBangEffectDesc"
}

**Additional Topics:** Equipment and Consumables, User Interface

### helpers.EffectsList._FlashBangEffectDesc._isMarkedForPlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._FlashBangEffectDesc"
}

**Additional Topics:** Equipment and Consumables, User Interface

### helpers.EffectsList._FlashBangEffectDesc.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, effects, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._FlashBangEffectDesc"
}

**Additional Topics:** Equipment and Consumables, User Interface

### helpers.EffectsList._FlashBangEffectDesc.delete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elem, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._FlashBangEffectDesc"
}

**Additional Topics:** Equipment and Consumables, User Interface

### helpers.EffectsList._FlashBangEffectDesc.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._FlashBangEffectDesc"
}

**Additional Topics:** Equipment and Consumables, User Interface

### helpers.EffectsList._FriendlyFlashBangEffectDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "TYPE", 
    "_isMarkedForPlay"
  ], 
  "bases": [
    "helpers.EffectsList._FlashBangEffectDesc"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### helpers.EffectsList._FriendlyFlashBangEffectDesc._isMarkedForPlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._FriendlyFlashBangEffectDesc"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### helpers.EffectsList._LifetimeSoundEffectDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "TYPE"
  ], 
  "bases": [
    "helpers.EffectsList._DestructionSoundEffectDesc"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList._LightEffectDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "TYPE", 
    "_alwaysUpdate", 
    "_callbackCreate", 
    "_castShadows", 
    "_color", 
    "_colorAnimation", 
    "_innerRadius", 
    "_multiplierAnimation", 
    "_offset", 
    "_outerRadius", 
    "create", 
    "delete", 
    "reattach"
  ], 
  "bases": [
    "helpers.EffectsList._EffectDesc"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList._LightEffectDesc._callbackCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._LightEffectDesc"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### helpers.EffectsList._LightEffectDesc.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, effects, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._LightEffectDesc"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList._LightEffectDesc.delete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elem, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._LightEffectDesc"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList._LightEffectDesc.reattach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elem, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._LightEffectDesc"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList._ModelEffectDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "TYPE", 
    "_animation", 
    "_modelName", 
    "create", 
    "delete", 
    "prerequisites", 
    "reattach"
  ], 
  "bases": [
    "helpers.EffectsList._EffectDesc"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### helpers.EffectsList._ModelEffectDesc.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, effects, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._ModelEffectDesc"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### helpers.EffectsList._ModelEffectDesc.delete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elem, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._ModelEffectDesc"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### helpers.EffectsList._ModelEffectDesc.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._ModelEffectDesc"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### helpers.EffectsList._ModelEffectDesc.reattach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elem, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._ModelEffectDesc"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### helpers.EffectsList._NodeSoundEffectDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "TYPE", 
    "_dopplerEffect", 
    "create", 
    "effectUniqId", 
    "nextUniqueID"
  ], 
  "bases": [
    "helpers.EffectsList._BaseSoundEvent"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, XML and Game Configuration

### helpers.EffectsList._NodeSoundEffectDesc.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, effects, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._NodeSoundEffectDesc"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, XML and Game Configuration

### helpers.EffectsList._NodeSoundEffectDesc.nextUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._NodeSoundEffectDesc"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, XML and Game Configuration

### helpers.EffectsList._NodeWithLocal

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "actualNode", 
    "attach"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### helpers.EffectsList._NodeWithLocal.actualNode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList._NodeWithLocal"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### helpers.EffectsList._NodeWithLocal.attach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attachment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._NodeWithLocal"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### helpers.EffectsList._PixieEffectDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "TYPE", 
    "_PixieEffectDesc__prototypePixies", 
    "_alwaysUpdate", 
    "_callbackAfterLoading", 
    "_callbackCreate", 
    "_files", 
    "_force", 
    "_havokFiles", 
    "_orientByClosestSurfaceNormal", 
    "_surfaceMatKinds", 
    "create", 
    "delete", 
    "prerequisites", 
    "reattach"
  ], 
  "bases": [
    "helpers.EffectsList._EffectDesc"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList._PixieEffectDesc._callbackAfterLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pixieBG, elem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._PixieEffectDesc"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### helpers.EffectsList._PixieEffectDesc._callbackCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._PixieEffectDesc"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### helpers.EffectsList._PixieEffectDesc.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, effects, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._PixieEffectDesc"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList._PixieEffectDesc.delete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elem, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._PixieEffectDesc"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList._PixieEffectDesc.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._PixieEffectDesc"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList._PixieEffectDesc.reattach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elem, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._PixieEffectDesc"
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList._PostProcessEffectDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "TYPE", 
    "create", 
    "delete", 
    "prerequisites"
  ], 
  "bases": [
    "helpers.EffectsList._EffectDesc"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### helpers.EffectsList._PostProcessEffectDesc.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, effects, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._PostProcessEffectDesc"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### helpers.EffectsList._PostProcessEffectDesc.delete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elem, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._PostProcessEffectDesc"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### helpers.EffectsList._PostProcessEffectDesc.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._PostProcessEffectDesc"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### helpers.EffectsList._ShockWaveEffectDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "TYPE"
  ], 
  "bases": [
    "helpers.EffectsList._EffectDesc"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList._ShotSoundEffectDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "TYPE", 
    "create"
  ], 
  "bases": [
    "helpers.EffectsList._BaseSoundEvent"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList._ShotSoundEffectDesc.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, effects, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._ShotSoundEffectDesc"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList._SoundEffectDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "TYPE", 
    "_SoundEffectDesc__lobbyContext", 
    "_SoundEffectDesc__sessionProvider", 
    "_SoundEffectDesc__setFriendlyFireRTPC", 
    "_dynamic", 
    "_impactNames", 
    "_soundName", 
    "_soundNames", 
    "_stopSyncVisual", 
    "_switch_impact_surface", 
    "_switch_shell_type", 
    "create", 
    "delete", 
    "prerequisites", 
    "reattach"
  ], 
  "bases": [
    "helpers.EffectsList._EffectDesc"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList._SoundEffectDesc._SoundEffectDesc__setFriendlyFireRTPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, sound, soundNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._SoundEffectDesc"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### helpers.EffectsList._SoundEffectDesc.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, effects, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._SoundEffectDesc"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList._SoundEffectDesc.delete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elem, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._SoundEffectDesc"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList._SoundEffectDesc.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._SoundEffectDesc"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList._SoundEffectDesc.reattach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elem, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._SoundEffectDesc"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList._StopEmissionEffectDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "TYPE", 
    "create"
  ], 
  "bases": [
    "helpers.EffectsList._EffectDesc"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### helpers.EffectsList._StopEmissionEffectDesc.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, effects, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._StopEmissionEffectDesc"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### helpers.EffectsList._TracerDelaySound

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_TracerDelaySound__getSoundName", 
    "_TracerDelaySound__needPlay", 
    "_TracerDelaySound__playSound", 
    "_TracerDelaySound__sessionProvider", 
    "_TracerDelaySound__soundDelayBeforeEnd", 
    "_soundName", 
    "create", 
    "delete"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Timers and Scheduling

### helpers.EffectsList._TracerDelaySound._TracerDelaySound__getSoundName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._TracerDelaySound"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Timers and Scheduling

### helpers.EffectsList._TracerDelaySound._TracerDelaySound__needPlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisionTime, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._TracerDelaySound"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Timers and Scheduling

### helpers.EffectsList._TracerDelaySound._TracerDelaySound__playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, soundName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._TracerDelaySound"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Timers and Scheduling

### helpers.EffectsList._TracerDelaySound.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundObject, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._TracerDelaySound"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Timers and Scheduling

### helpers.EffectsList._TracerDelaySound.delete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._TracerDelaySound"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Timers and Scheduling

### helpers.EffectsList._TracerDelaySoundState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "soundCallback", 
    "soundObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Timers and Scheduling

### helpers.EffectsList._TracerSoundEffectDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "TYPE", 
    "_TracerSoundEffectDesc__tracerDelaySound", 
    "_canCreateSoundObject", 
    "_getName", 
    "_isPlayer", 
    "_register", 
    "create", 
    "delete", 
    "shellTypesMap"
  ], 
  "bases": [
    "helpers.EffectsList._NodeSoundEffectDesc"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList._TracerSoundEffectDesc._canCreateSoundObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._TracerSoundEffectDesc"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList._TracerSoundEffectDesc._getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._TracerSoundEffectDesc"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList._TracerSoundEffectDesc._isPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._TracerSoundEffectDesc"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList._TracerSoundEffectDesc._register

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._TracerSoundEffectDesc"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList._TracerSoundEffectDesc.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, effects, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._TracerSoundEffectDesc"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList._TracerSoundEffectDesc.delete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elem, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._TracerSoundEffectDesc"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList._VisibilityEffectDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "TYPE", 
    "_hasInitial", 
    "_initial", 
    "create", 
    "delete"
  ], 
  "bases": [
    "helpers.EffectsList._EffectDesc"
  ]
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables

### helpers.EffectsList._VisibilityEffectDesc.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, effects, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._VisibilityEffectDesc"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables

### helpers.EffectsList._VisibilityEffectDesc.delete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elem, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EffectsList._VisibilityEffectDesc"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables

### helpers.EffectsList._createEffectDesc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eType, dataSection)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList._findTargetModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model, nodes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### helpers.EffectsList._findTargetNode

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### helpers.EffectsList._findTargetNodeSafe

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### helpers.EffectsList._getDamageSize

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### helpers.EffectsList._getDynCollisionTransformProvider

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (entityID, componentIDx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList._getHitPoint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model, nodeName, args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList._getSurfaceAlignedTransform

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList._isPyModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### helpers.EffectsList._isVehiclePresent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### helpers.EffectsList._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### helpers.EffectsList._raiseWrongConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (paramName, effectType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### helpers.EffectsList.effectsFromSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### helpers.EffectsList.getGunSoundObject

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList.getGunSoundObjectDistance

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.EffectsList.intern

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### helpers.EffectsList.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.partial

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

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.reflectedNamedTuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.reload

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### helpers.EffectsList.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### helpers.EffectsList.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### helpers.EffectsList.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

## Relationships

- helpers.EffectsList._BaseSoundEvent - **INHERITS** -> helpers.EffectsList._EffectDesc (Runtime class __bases__)
- helpers.EffectsList._BaseSoundEvent - **DECLARES_METHOD** -> helpers.EffectsList._BaseSoundEvent.reattach (Runtime class dictionary)
- helpers.EffectsList._BaseSoundEvent - **DECLARES_METHOD** -> helpers.EffectsList._BaseSoundEvent._isPlayer (Runtime class dictionary)
- helpers.EffectsList._BaseSoundEvent - **DECLARES_METHOD** -> helpers.EffectsList._BaseSoundEvent.prerequisites (Runtime class dictionary)
- helpers.EffectsList._BaseSoundEvent - **DECLARES_METHOD** -> helpers.EffectsList._BaseSoundEvent._register (Runtime class dictionary)
- helpers.EffectsList._BaseSoundEvent - **DECLARES_METHOD** -> helpers.EffectsList._BaseSoundEvent._makeElem (Runtime class dictionary)
- helpers.EffectsList._BaseSoundEvent - **DECLARES_METHOD** -> helpers.EffectsList._BaseSoundEvent._getName (Runtime class dictionary)
- helpers.EffectsList._BaseSoundEvent - **DECLARES_METHOD** -> helpers.EffectsList._BaseSoundEvent.delete (Runtime class dictionary)
- helpers.EffectsList.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.EffectsList._FlashBangEffectDesc - **INHERITS** -> helpers.EffectsList._EffectDesc (Runtime class __bases__)
- helpers.EffectsList._FlashBangEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._FlashBangEffectDesc._isMarkedForPlay (Runtime class dictionary)
- helpers.EffectsList._FlashBangEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._FlashBangEffectDesc.prerequisites (Runtime class dictionary)
- helpers.EffectsList._FlashBangEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._FlashBangEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._FlashBangEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._FlashBangEffectDesc._FlashBangEffectDesc__removeMe (Runtime class dictionary)
- helpers.EffectsList._FlashBangEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._FlashBangEffectDesc.delete (Runtime class dictionary)
- helpers.EffectsList.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.EffectsList - **IMPORTS** -> WWISE (Runtime module namespace reference)
- helpers.EffectsList - **IMPORTS** -> random (Runtime module namespace reference)
- helpers.EffectsList._DestructionSoundEffectDesc - **INHERITS** -> helpers.EffectsList._BaseSoundEvent (Runtime class __bases__)
- helpers.EffectsList._DestructionSoundEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._DestructionSoundEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._DestructionSoundEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._DestructionSoundEffectDesc._DestructionSoundEffectDesc__readParameters (Runtime class dictionary)
- helpers.EffectsList - **IMPORTS** -> helpers.DecalMap (Runtime module namespace reference)
- helpers.EffectsList.KeyPoint - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- helpers.EffectsList.KeyPoint - **DECLARES_PROPERTY** -> helpers.EffectsList.KeyPoint.name (Runtime property descriptor)
- helpers.EffectsList.KeyPoint - **DECLARES_METHOD** -> helpers.EffectsList.KeyPoint._make (Runtime class dictionary)
- helpers.EffectsList.KeyPoint - **DECLARES_METHOD** -> helpers.EffectsList.KeyPoint._replace (Runtime class dictionary)
- helpers.EffectsList.KeyPoint - **DECLARES_METHOD** -> helpers.EffectsList.KeyPoint._asdict (Runtime class dictionary)
- helpers.EffectsList.KeyPoint - **DECLARES_PROPERTY** -> helpers.EffectsList.KeyPoint.time (Runtime property descriptor)
- helpers.EffectsList.SoundStartParam - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- helpers.EffectsList.SoundStartParam - **DECLARES_PROPERTY** -> helpers.EffectsList.SoundStartParam.name (Runtime property descriptor)
- helpers.EffectsList.SoundStartParam - **DECLARES_METHOD** -> helpers.EffectsList.SoundStartParam._make (Runtime class dictionary)
- helpers.EffectsList.SoundStartParam - **DECLARES_PROPERTY** -> helpers.EffectsList.SoundStartParam.value (Runtime property descriptor)
- helpers.EffectsList.SoundStartParam - **DECLARES_METHOD** -> helpers.EffectsList.SoundStartParam._replace (Runtime class dictionary)
- helpers.EffectsList.SoundStartParam - **DECLARES_METHOD** -> helpers.EffectsList.SoundStartParam._asdict (Runtime class dictionary)
- helpers.EffectsList.EffectsListPlayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.EffectsList.EffectsListPlayer - **DECLARES_METHOD** -> helpers.EffectsList.EffectsListPlayer.reattachTo (Runtime class dictionary)
- helpers.EffectsList.EffectsListPlayer - **DECLARES_METHOD** -> helpers.EffectsList.EffectsListPlayer.play (Runtime class dictionary)
- helpers.EffectsList.EffectsListPlayer - **DECLARES_METHOD** -> helpers.EffectsList.EffectsListPlayer.clear (Runtime class dictionary)
- helpers.EffectsList.EffectsListPlayer - **DECLARES_METHOD** -> helpers.EffectsList.EffectsListPlayer.stop (Runtime class dictionary)
- helpers.EffectsList.EffectsListPlayer - **DECLARES_PROPERTY** -> helpers.EffectsList.EffectsListPlayer.effectsList (Runtime property descriptor)
- helpers.EffectsList.EffectsListPlayer - **DECLARES_METHOD** -> helpers.EffectsList.EffectsListPlayer._EffectsListPlayer__isNeedToPlay (Runtime class dictionary)
- helpers.EffectsList.EffectsListPlayer - **DECLARES_METHOD** -> helpers.EffectsList.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx (Runtime class dictionary)
- helpers.EffectsList.EffectsListPlayer - **DECLARES_METHOD** -> helpers.EffectsList.EffectsListPlayer._EffectsListPlayer__playKeyPoint (Runtime class dictionary)
- helpers.EffectsList.EffectsListPlayer - **DECLARES_METHOD** -> helpers.EffectsList.EffectsListPlayer.keyOff (Runtime class dictionary)
- helpers.EffectsList.EffectsListPlayer - **DECLARES_PROPERTY** -> helpers.EffectsList.EffectsListPlayer.isPlaying (Runtime property descriptor)
- helpers.EffectsList._ShotSoundEffectDesc - **INHERITS** -> helpers.EffectsList._BaseSoundEvent (Runtime class __bases__)
- helpers.EffectsList._ShotSoundEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._ShotSoundEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList - **IMPORTS** -> Math (Runtime module namespace reference)
- helpers.EffectsList._TracerDelaySound - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.EffectsList._TracerDelaySound - **DECLARES_METHOD** -> helpers.EffectsList._TracerDelaySound._TracerDelaySound__needPlay (Runtime class dictionary)
- helpers.EffectsList._TracerDelaySound - **DECLARES_METHOD** -> helpers.EffectsList._TracerDelaySound.create (Runtime class dictionary)
- helpers.EffectsList._TracerDelaySound - **DECLARES_METHOD** -> helpers.EffectsList._TracerDelaySound._TracerDelaySound__playSound (Runtime class dictionary)
- helpers.EffectsList._TracerDelaySound - **DECLARES_METHOD** -> helpers.EffectsList._TracerDelaySound._TracerDelaySound__getSoundName (Runtime class dictionary)
- helpers.EffectsList._TracerDelaySound - **DECLARES_METHOD** -> helpers.EffectsList._TracerDelaySound.delete (Runtime class dictionary)
- helpers.EffectsList.ImpactNames - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- helpers.EffectsList.ImpactNames - **DECLARES_METHOD** -> helpers.EffectsList.ImpactNames._make (Runtime class dictionary)
- helpers.EffectsList.ImpactNames - **DECLARES_PROPERTY** -> helpers.EffectsList.ImpactNames.impactPC_NPC (Runtime property descriptor)
- helpers.EffectsList.ImpactNames - **DECLARES_PROPERTY** -> helpers.EffectsList.ImpactNames.impactFNPC_PC (Runtime property descriptor)
- helpers.EffectsList.ImpactNames - **DECLARES_METHOD** -> helpers.EffectsList.ImpactNames._asdict (Runtime class dictionary)
- helpers.EffectsList.ImpactNames - **DECLARES_PROPERTY** -> helpers.EffectsList.ImpactNames.impactNPC_NPC (Runtime property descriptor)
- helpers.EffectsList.ImpactNames - **DECLARES_METHOD** -> helpers.EffectsList.ImpactNames._replace (Runtime class dictionary)
- helpers.EffectsList.ImpactNames - **DECLARES_PROPERTY** -> helpers.EffectsList.ImpactNames.impactNPC_PC (Runtime property descriptor)
- helpers.EffectsList._StopEmissionEffectDesc - **INHERITS** -> helpers.EffectsList._EffectDesc (Runtime class __bases__)
- helpers.EffectsList._StopEmissionEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._StopEmissionEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList.RespawnDestroyEffect - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.EffectsList.RespawnDestroyEffect - **DECLARES_METHOD** -> helpers.EffectsList.RespawnDestroyEffect.play (Runtime class dictionary)
- helpers.EffectsList.RespawnDestroyEffect - **DECLARES_METHOD** -> helpers.EffectsList.RespawnDestroyEffect._RespawnDestroyEffect__playDestroyEffect (Runtime class dictionary)
- helpers.EffectsList._NodeSoundEffectDesc - **INHERITS** -> helpers.EffectsList._BaseSoundEvent (Runtime class __bases__)
- helpers.EffectsList._NodeSoundEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._NodeSoundEffectDesc.nextUniqueID (Runtime class dictionary)
- helpers.EffectsList._NodeSoundEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._NodeSoundEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.EffectsList.Enum - **DECLARES_METHOD** -> helpers.EffectsList.Enum._member_type_ (Runtime class dictionary)
- helpers.EffectsList.Enum - **DECLARES_METHOD** -> helpers.EffectsList.Enum._convert (Runtime class dictionary)
- helpers.EffectsList - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- helpers.EffectsList._AutoShootTracerSoundEffectDesc - **INHERITS** -> helpers.EffectsList._TracerSoundEffectDesc (Runtime class __bases__)
- helpers.EffectsList._AutoShootTracerSoundEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._AutoShootTracerSoundEffectDesc._canCreateSoundObject (Runtime class dictionary)
- helpers.EffectsList._AnimationEffectDesc - **INHERITS** -> helpers.EffectsList._EffectDesc (Runtime class __bases__)
- helpers.EffectsList._AnimationEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._AnimationEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._AnimationEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._AnimationEffectDesc.delete (Runtime class dictionary)
- helpers.EffectsList._EffectDesc - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.EffectsList._EffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._EffectDesc.reattach (Runtime class dictionary)
- helpers.EffectsList._EffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._EffectDesc.prerequisites (Runtime class dictionary)
- helpers.EffectsList._EffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._EffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._EffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._EffectDesc.delete (Runtime class dictionary)
- helpers.EffectsList - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- helpers.EffectsList.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_PROPERTY** -> helpers.EffectsList.IBattleSessionProvider.dynamic (Runtime property descriptor)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_PROPERTY** -> helpers.EffectsList.IBattleSessionProvider.battleCache (Runtime property descriptor)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_PROPERTY** -> helpers.EffectsList.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.start (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.exit (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_PROPERTY** -> helpers.EffectsList.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.stop (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_PROPERTY** -> helpers.EffectsList.IBattleSessionProvider.shared (Runtime property descriptor)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_PROPERTY** -> helpers.EffectsList.IBattleSessionProvider.invitations (Runtime property descriptor)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.getCtx (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.EffectsList.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- helpers.EffectsList._CollisionDamageSoundEffectDesc - **INHERITS** -> helpers.EffectsList._BaseSoundEvent (Runtime class __bases__)
- helpers.EffectsList._CollisionDamageSoundEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._CollisionDamageSoundEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- helpers.EffectsList - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- helpers.EffectsList.EffectsTimeLine - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- helpers.EffectsList.EffectsTimeLine - **DECLARES_METHOD** -> helpers.EffectsList.EffectsTimeLine._make (Runtime class dictionary)
- helpers.EffectsList.EffectsTimeLine - **DECLARES_PROPERTY** -> helpers.EffectsList.EffectsTimeLine.keyPoints (Runtime property descriptor)
- helpers.EffectsList.EffectsTimeLine - **DECLARES_PROPERTY** -> helpers.EffectsList.EffectsTimeLine.effectsList (Runtime property descriptor)
- helpers.EffectsList.EffectsTimeLine - **DECLARES_METHOD** -> helpers.EffectsList.EffectsTimeLine._replace (Runtime class dictionary)
- helpers.EffectsList.EffectsTimeLine - **DECLARES_METHOD** -> helpers.EffectsList.EffectsTimeLine._asdict (Runtime class dictionary)
- helpers.EffectsList._CollisionSoundEffectDesc - **INHERITS** -> helpers.EffectsList._BaseSoundEvent (Runtime class __bases__)
- helpers.EffectsList._CollisionSoundEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._CollisionSoundEffectDesc._CollisionSoundEffectDesc__parceNames (Runtime class dictionary)
- helpers.EffectsList._CollisionSoundEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._CollisionSoundEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._CollisionSoundEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._CollisionSoundEffectDesc._getName (Runtime class dictionary)
- helpers.EffectsList.EPIC_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.EffectsList._ModelEffectDesc - **INHERITS** -> helpers.EffectsList._EffectDesc (Runtime class __bases__)
- helpers.EffectsList._ModelEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._ModelEffectDesc.reattach (Runtime class dictionary)
- helpers.EffectsList._ModelEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._ModelEffectDesc.prerequisites (Runtime class dictionary)
- helpers.EffectsList._ModelEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._ModelEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._ModelEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._ModelEffectDesc.delete (Runtime class dictionary)
- helpers.EffectsList._LightEffectDesc - **INHERITS** -> helpers.EffectsList._EffectDesc (Runtime class __bases__)
- helpers.EffectsList._LightEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._LightEffectDesc.reattach (Runtime class dictionary)
- helpers.EffectsList._LightEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._LightEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._LightEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._LightEffectDesc._callbackCreate (Runtime class dictionary)
- helpers.EffectsList._LightEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._LightEffectDesc.delete (Runtime class dictionary)
- helpers.EffectsList._TracerSoundEffectDesc - **INHERITS** -> helpers.EffectsList._NodeSoundEffectDesc (Runtime class __bases__)
- helpers.EffectsList._TracerSoundEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._TracerSoundEffectDesc._isPlayer (Runtime class dictionary)
- helpers.EffectsList._TracerSoundEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._TracerSoundEffectDesc._canCreateSoundObject (Runtime class dictionary)
- helpers.EffectsList._TracerSoundEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._TracerSoundEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._TracerSoundEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._TracerSoundEffectDesc._register (Runtime class dictionary)
- helpers.EffectsList._TracerSoundEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._TracerSoundEffectDesc._getName (Runtime class dictionary)
- helpers.EffectsList._TracerSoundEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._TracerSoundEffectDesc.delete (Runtime class dictionary)
- helpers.EffectsList._PixieEffectDesc - **INHERITS** -> helpers.EffectsList._EffectDesc (Runtime class __bases__)
- helpers.EffectsList._PixieEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._PixieEffectDesc.reattach (Runtime class dictionary)
- helpers.EffectsList._PixieEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._PixieEffectDesc._callbackAfterLoading (Runtime class dictionary)
- helpers.EffectsList._PixieEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._PixieEffectDesc.prerequisites (Runtime class dictionary)
- helpers.EffectsList._PixieEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._PixieEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._PixieEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._PixieEffectDesc._callbackCreate (Runtime class dictionary)
- helpers.EffectsList._PixieEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._PixieEffectDesc.delete (Runtime class dictionary)
- helpers.EffectsList._SoundEffectDesc - **INHERITS** -> helpers.EffectsList._EffectDesc (Runtime class __bases__)
- helpers.EffectsList._SoundEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._SoundEffectDesc.reattach (Runtime class dictionary)
- helpers.EffectsList._SoundEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._SoundEffectDesc.prerequisites (Runtime class dictionary)
- helpers.EffectsList._SoundEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._SoundEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._SoundEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._SoundEffectDesc._SoundEffectDesc__setFriendlyFireRTPC (Runtime class dictionary)
- helpers.EffectsList._SoundEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._SoundEffectDesc.delete (Runtime class dictionary)
- helpers.EffectsList._DecalEffectDesc - **INHERITS** -> helpers.EffectsList._EffectDesc (Runtime class __bases__)
- helpers.EffectsList._DecalEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._DecalEffectDesc.delete (Runtime class dictionary)
- helpers.EffectsList._DecalEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._DecalEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList - **IMPORTS** -> AnimationSequence (Runtime module namespace reference)
- helpers.EffectsList.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.getCredentials (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.getRegionCode (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.getServerSettings (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_PROPERTY** -> helpers.EffectsList.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.isAccountComplete (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.getPeripheryName (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.setCredentials (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.update (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.setServerSettings (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.setAccountComplete (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.getBattlesCount (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.clear (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.getGuiCtx (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext - **DECLARES_PROPERTY** -> helpers.EffectsList.ILobbyContext.collectUiStats (Runtime property descriptor)
- helpers.EffectsList.ILobbyContext - **DECLARES_METHOD** -> helpers.EffectsList.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- helpers.EffectsList._PostProcessEffectDesc - **INHERITS** -> helpers.EffectsList._EffectDesc (Runtime class __bases__)
- helpers.EffectsList._PostProcessEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._PostProcessEffectDesc.prerequisites (Runtime class dictionary)
- helpers.EffectsList._PostProcessEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._PostProcessEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._PostProcessEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._PostProcessEffectDesc.delete (Runtime class dictionary)
- helpers.EffectsList.PixieBG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.EffectsList.PixieBG - **DECLARES_METHOD** -> helpers.EffectsList.PixieBG.onLoad (Runtime class dictionary)
- helpers.EffectsList.PixieBG - **DECLARES_METHOD** -> helpers.EffectsList.PixieBG.scale (Runtime class dictionary)
- helpers.EffectsList.PixieBG - **DECLARES_METHOD** -> helpers.EffectsList.PixieBG.force (Runtime class dictionary)
- helpers.EffectsList.PixieBG - **DECLARES_METHOD** -> helpers.EffectsList.PixieBG.enablePixie (Runtime class dictionary)
- helpers.EffectsList.PixieBG - **DECLARES_METHOD** -> helpers.EffectsList.PixieBG.clear (Runtime class dictionary)
- helpers.EffectsList.PixieBG - **DECLARES_METHOD** -> helpers.EffectsList.PixieBG.onPixieLoaded (Runtime class dictionary)
- helpers.EffectsList.PixieBG - **DECLARES_METHOD** -> helpers.EffectsList.PixieBG.stopEmission (Runtime class dictionary)
- helpers.EffectsList.PixieBG - **DECLARES_METHOD** -> helpers.EffectsList.PixieBG.stopLoading (Runtime class dictionary)
- helpers.EffectsList.PixieBG - **DECLARES_METHOD** -> helpers.EffectsList.PixieBG.destroy (Runtime class dictionary)
- helpers.EffectsList._ShockWaveEffectDesc - **INHERITS** -> helpers.EffectsList._EffectDesc (Runtime class __bases__)
- helpers.EffectsList - **IMPORTS** -> material_kinds (Runtime module namespace reference)
- helpers.EffectsList.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- helpers.EffectsList._TracerDelaySoundState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.EffectsList - **IMPORTS** -> logging (Runtime module namespace reference)
- helpers.EffectsList.EFFECT_DELETE_REASON - **INHERITS** -> enum.Enum (Runtime class __bases__)
- helpers.EffectsList.EFFECT_DELETE_REASON - **DECLARES_METHOD** -> helpers.EffectsList.EFFECT_DELETE_REASON._member_type_ (Runtime class dictionary)
- helpers.EffectsList.EffectsList - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.EffectsList.EffectsList - **DECLARES_METHOD** -> helpers.EffectsList.EffectsList.reattachTo (Runtime class dictionary)
- helpers.EffectsList.EffectsList - **DECLARES_METHOD** -> helpers.EffectsList.EffectsList.detachFrom (Runtime class dictionary)
- helpers.EffectsList.EffectsList - **DECLARES_METHOD** -> helpers.EffectsList.EffectsList.prerequisites (Runtime class dictionary)
- helpers.EffectsList.EffectsList - **DECLARES_METHOD** -> helpers.EffectsList.EffectsList.descriptors (Runtime class dictionary)
- helpers.EffectsList.EffectsList - **DECLARES_METHOD** -> helpers.EffectsList.EffectsList.detachAllFrom (Runtime class dictionary)
- helpers.EffectsList.EffectsList - **DECLARES_METHOD** -> helpers.EffectsList.EffectsList.attachTo (Runtime class dictionary)
- helpers.EffectsList._NodeWithLocal - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.EffectsList._NodeWithLocal - **DECLARES_METHOD** -> helpers.EffectsList._NodeWithLocal.attach (Runtime class dictionary)
- helpers.EffectsList._NodeWithLocal - **DECLARES_PROPERTY** -> helpers.EffectsList._NodeWithLocal.actualNode (Runtime property descriptor)
- helpers.EffectsList.EffectsTimeLinePrereqs - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- helpers.EffectsList.EffectsTimeLinePrereqs - **DECLARES_METHOD** -> helpers.EffectsList.EffectsTimeLinePrereqs._make (Runtime class dictionary)
- helpers.EffectsList.EffectsTimeLinePrereqs - **DECLARES_PROPERTY** -> helpers.EffectsList.EffectsTimeLinePrereqs.keyPoints (Runtime property descriptor)
- helpers.EffectsList.EffectsTimeLinePrereqs - **DECLARES_PROPERTY** -> helpers.EffectsList.EffectsTimeLinePrereqs.effectsList (Runtime property descriptor)
- helpers.EffectsList.EffectsTimeLinePrereqs - **DECLARES_METHOD** -> helpers.EffectsList.EffectsTimeLinePrereqs._replace (Runtime class dictionary)
- helpers.EffectsList.EffectsTimeLinePrereqs - **DECLARES_PROPERTY** -> helpers.EffectsList.EffectsTimeLinePrereqs.prereqs (Runtime property descriptor)
- helpers.EffectsList.EffectsTimeLinePrereqs - **DECLARES_METHOD** -> helpers.EffectsList.EffectsTimeLinePrereqs._asdict (Runtime class dictionary)
- helpers.EffectsList - **IMPORTS** -> helpers (Runtime module namespace reference)
- helpers.EffectsList._FriendlyFlashBangEffectDesc - **INHERITS** -> helpers.EffectsList._FlashBangEffectDesc (Runtime class __bases__)
- helpers.EffectsList._FriendlyFlashBangEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._FriendlyFlashBangEffectDesc._isMarkedForPlay (Runtime class dictionary)
- helpers.EffectsList.SpecialKeyPointNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.EffectsList._VisibilityEffectDesc - **INHERITS** -> helpers.EffectsList._EffectDesc (Runtime class __bases__)
- helpers.EffectsList._VisibilityEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._VisibilityEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._VisibilityEffectDesc - **DECLARES_METHOD** -> helpers.EffectsList._VisibilityEffectDesc.delete (Runtime class dictionary)
- helpers.EffectsList._LifetimeSoundEffectDesc - **INHERITS** -> helpers.EffectsList._DestructionSoundEffectDesc (Runtime class __bases__)