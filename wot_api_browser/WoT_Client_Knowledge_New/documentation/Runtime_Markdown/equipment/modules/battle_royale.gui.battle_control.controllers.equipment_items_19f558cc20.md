# battle_royale.gui.battle_control.controllers.equipment_items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/battle_royale.gui.battle_control.controllers.equipment_items
- **Objects:** 228
- **Updated:** 2026-12-02 10:57:35

## Objects

### battle_royale.gui.battle_control.controllers.equipment_items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/equipment_items.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "ANIMATION_TYPES", 
    "BattleRoyaleEquipments", 
    "BigWorld", 
    "CorrodingShotInfo", 
    "EQUIPMENT_STAGES", 
    "IBattleSessionProvider", 
    "InCooldownError", 
    "MapCaseMode", 
    "_ActivationError", 
    "_AdaptationHealthRestore", 
    "_AfterburningItem", 
    "_ArcadeBomber", 
    "_ArcadeBomberItem", 
    "_ArcadeMineFieldBattleRoyaleItem", 
    "_ArcadeMineFieldItem", 
    "_ArcadeSmoke", 
    "_ArcadeSmokeItem", 
    "_ArtilleryItem", 
    "_BRReplayBomber", 
    "_BRReplayCorrodingShot", 
    "_BRReplayMinefield", 
    "_BRReplaySmoke", 
    "_BRReplaySpawnBot", 
    "_BRReplayThunderStrike", 
    "_BomberStrikeSelector", 
    "_BotSpawner", 
    "_BuffItem", 
    "_CorrodingShot", 
    "_CorrodingShotIndicator", 
    "_EquipmentItem", 
    "_FireCircle", 
    "_GameplayConsumableItem", 
    "_RegenerationKitBattleRoyaleItem", 
    "_RepairBattleRoyaleCrewAndModules", 
    "_RepairCrewAndModules", 
    "_RepairPointItem", 
    "_ReplayAfterburningItem", 
    "_ReplayArtilleryItem", 
    "_ReplayBomberItem", 
    "_ReplayItem", 
    "_ReplayOrderItem", 
    "_ReplaySmokeItem", 
    "_ShotPassion", 
    "_ThunderStrike", 
    "_TriggerItem", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "importlib", 
    "namedtuple", 
    "registerBREquipmentsItems", 
    "registerEquipmentItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.ANIMATION_TYPES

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

**Additional Topics:** Animation, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.BattleRoyaleEquipments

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CorrodingShotInfo(stage, endTime)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "endTime", 
    "stage"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CorrodingShotInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CorrodingShotInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo.endTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo.stage

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Social Features and Communication

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Controls and Input

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Security and Validation

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.InCooldownError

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ActivationError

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ActivationError._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ActivationError"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ActivationError._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ActivationError object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ActivationError"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ActivationError._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ActivationError object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ActivationError"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ActivationError.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ActivationError"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ActivationError.key

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ActivationError"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._AdaptationHealthRestore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getEntitiesIterator", 
    "getTags", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem"
  ]
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._AdaptationHealthRestore.getEntitiesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AdaptationHealthRestore"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._AdaptationHealthRestore.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AdaptationHealthRestore"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._AdaptationHealthRestore.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AdaptationHealthRestore"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._AfterburningItem__cleanAlmostReadySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._AfterburningItem__cleanFullReadySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._AfterburningItem__createAndPlaySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._AfterburningItem__playSoundOnce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._AfterburningItem__processReadyStateSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeRemaining)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._cleanReadyStageSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._playAlmostChargedSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._playChargedSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._soundUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevQuantity, quantity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem.becomeReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem.getEntitiesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ArcadeBomber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeBomberItem", 
    "battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector"
  ]
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ArcadeBomberItem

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

**Additional Topics:** Aiming and Accuracy, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ArcadeBomberItem._getErrorMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ArcadeBomberItem"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ArcadeBomberItem.getAimingControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ArcadeBomberItem"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Battle Modes and Scenarios, Entities and Components

### battle_royale.gui.battle_control.controllers.equipment_items._ArcadeMineFieldBattleRoyaleItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getErrorMsg"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldItem", 
    "battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector"
  ]
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ArcadeMineFieldBattleRoyaleItem._getErrorMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ArcadeMineFieldBattleRoyaleItem"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ArcadeMineFieldItem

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

**Additional Topics:** Aiming and Accuracy, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ArcadeMineFieldItem.getAimingControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ArcadeMineFieldItem"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Battle Modes and Scenarios, Entities and Components

### battle_royale.gui.battle_control.controllers.equipment_items._ArcadeSmoke

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeSmokeItem", 
    "battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector"
  ]
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Visual Effects, Entities and Components

### battle_royale.gui.battle_control.controllers.equipment_items._ArcadeSmokeItem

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

**Additional Topics:** Aiming and Accuracy, Battle Logic, Visual Effects, Entities and Components

### battle_royale.gui.battle_control.controllers.equipment_items._ArcadeSmokeItem._getErrorMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ArcadeSmokeItem"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Visual Effects, Entities and Components

### battle_royale.gui.battle_control.controllers.equipment_items._ArcadeSmokeItem.getAimingControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ArcadeSmokeItem"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Battle Modes and Scenarios, Visual Effects

### battle_royale.gui.battle_control.controllers.equipment_items._ArtilleryItem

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

**Additional Topics:** Aiming and Accuracy, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ArtilleryItem.getMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ArtilleryItem"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ArtilleryItem.getMarkerColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ArtilleryItem"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._BRReplayBomber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayBomberItem", 
    "battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.equipment_items._BRReplayCorrodingShot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BRReplayCorrodingShot__crosshairIndicator", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.equipment_items._BRReplayCorrodingShot.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._BRReplayCorrodingShot"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.equipment_items._BRReplayMinefield

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem", 
    "battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.equipment_items._BRReplaySmoke

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplaySmokeItem", 
    "battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector"
  ]
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._BRReplaySpawnBot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem", 
    "battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.equipment_items._BRReplayThunderStrike

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryItem", 
    "battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getStrikeSelector"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector.getStrikeSelector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "MAX_SHIFT", 
    "MIN_SHIFT", 
    "_getErrorMsg", 
    "getAimingControlMode", 
    "getStrikeSelector"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem", 
    "battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner._getErrorMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner.getAimingControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Battle Modes and Scenarios, Entities and Components

### battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner.getStrikeSelector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._BuffItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._BuffItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._BuffItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_CorrodingShot__crosshairIndicator", 
    "canActivate", 
    "canDeactivate", 
    "getEntitiesIterator", 
    "getTags", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot.canDeactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot.getEntitiesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShotIndicator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_CorrodingShotIndicator__EQUIPMENT_NAME", 
    "guiSessionProvider", 
    "updateIndicator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShotIndicator.updateIndicator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, stage, timeRemaining)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShotIndicator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem._getMarkerConfig

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Battle Interface and HUD

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem._getMarkerConfigName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Battle Interface and HUD

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem._getMarkerConfigTextColor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Battle Interface and HUD

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem._soundUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevQuantity, quantity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.activate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.alreadyReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.becomeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.becomeReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.canDeactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getActivationCode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getAnimationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Animation, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Python API and Object Model

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getEnemyMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Battle Interface and HUD

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getEnemyMarkerColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Battle Interface and HUD

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getEntitiesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getEquipmentID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Battle Interface and HUD

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getMarkerColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Battle Interface and HUD

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getPrevQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getPrevStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getTimeRemaining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Timers and Scheduling

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isAvailableToUse

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Entities and Components, Battle Logic, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isInCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isInPreparing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isQuantityUsed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isReusable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.setIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.setLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLocked)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.setQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.setServerPrevStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevStage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.showMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Battle Interface and HUD

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.showMinimapMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Interface and HUD, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.updateMapCase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.wasPreparationCanceled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._FireCircle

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._FireCircle.getEntitiesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._FireCircle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._FireCircle.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._FireCircle"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._GameplayConsumableItem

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

### battle_royale.gui.battle_control.controllers.equipment_items._GameplayConsumableItem.getEntitiesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._GameplayConsumableItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._GameplayConsumableItem.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._GameplayConsumableItem"
}

### battle_royale.gui.battle_control.controllers.equipment_items._RegenerationKitBattleRoyaleItem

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._RegenerationKitBattleRoyaleItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._RegenerationKitBattleRoyaleItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._RegenerationKitBattleRoyaleItem.getActivationCode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._RegenerationKitBattleRoyaleItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._RegenerationKitBattleRoyaleItem.getAnimationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._RegenerationKitBattleRoyaleItem"
}

**Additional Topics:** Animation, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._RepairBattleRoyaleCrewAndModules

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_RepairBattleRoyaleCrewAndModules__hasDebuffComponentsForStop", 
    "_canActivate"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules"
  ]
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._RepairBattleRoyaleCrewAndModules._RepairBattleRoyaleCrewAndModules__hasDebuffComponentsForStop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._RepairBattleRoyaleCrewAndModules"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Crew and Skills

### battle_royale.gui.battle_control.controllers.equipment_items._RepairBattleRoyaleCrewAndModules._canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._RepairBattleRoyaleCrewAndModules"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules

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

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules._getEntitiesAreSafeKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules._getEntityUserString

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Crew and Skills

### battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules.getEntitiesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._RepairPointItem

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._RepairPointItem.getEntitiesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._RepairPointItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._RepairPointItem.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._RepairPointItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._ReplayAfterburningItem__cleanAlmostReadySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._ReplayAfterburningItem__cleanFullReadySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._ReplayAfterburningItem__createAndPlaySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._ReplayAfterburningItem__playSoundOnce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._ReplayAfterburningItem__processReadyStateSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeRemaining)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._cleanReadyStageSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._playAlmostChargedSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._playChargedSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._soundUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevQuantity, quantity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem.becomeReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem.getEntitiesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayArtilleryItem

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

**Additional Topics:** Aiming and Accuracy, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayArtilleryItem.getMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayArtilleryItem"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayArtilleryItem.getMarkerColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayArtilleryItem"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayBomberItem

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
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayBomberItem.getAimingControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayBomberItem"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Battle Modes and Scenarios, Entities and Components

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayBomberItem.getMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayBomberItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Battle Interface and HUD

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ReplayItem__cooldownTime", 
    "canActivate", 
    "getCooldownPercents", 
    "getEntitiesIterator", 
    "getReplayTimeRemaining", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem.getCooldownPercents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem.getEntitiesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem.getReplayTimeRemaining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem._needActivateMapCase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem.getAimingControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Battle Modes and Scenarios, Entities and Components

### battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### battle_royale.gui.battle_control.controllers.equipment_items._ReplaySmokeItem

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

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ReplaySmokeItem.getMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ReplaySmokeItem"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ShotPassion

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
    "battle_royale.gui.battle_control.controllers.equipment_items._BuffItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ShotPassion.getEntitiesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ShotPassion"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ShotPassion.getTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ShotPassion"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "MAX_SHIFT", 
    "MIN_SHIFT", 
    "_getErrorMsg", 
    "getAimingControlMode", 
    "getStrikeSelector"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem", 
    "battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike._getErrorMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike.getAimingControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Battle Modes and Scenarios, Entities and Components

### battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike.getStrikeSelector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._TriggerItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getActivationCode"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items._TriggerItem.getActivationCode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.controllers.equipment_items._TriggerItem"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.registerBREquipmentsItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### battle_royale.gui.battle_control.controllers.equipment_items.registerEquipmentItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (equipmentName, itemCls, replayItemCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

## Relationships

- battle_royale.gui.battle_control.controllers.equipment_items.BattleRoyaleEquipments - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem.getAimingControlMode (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem.deactivate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem._needActivateMapCase (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplayOrderItem.update (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem.getEntitiesIterator (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._ReplayAfterburningItem__createAndPlaySound (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._ReplayAfterburningItem__cleanFullReadySound (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._ReplayAfterburningItem__playSoundOnce (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem.update (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._playAlmostChargedSound (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem.getTags (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._soundUpdate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem.clear (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._ReplayAfterburningItem__cleanAlmostReadySound (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._playChargedSound (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._cleanReadyStageSounds (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem._ReplayAfterburningItem__processReadyStateSounds (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem.canActivate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplayAfterburningItem.becomeReady (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items._FireCircle - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._FireCircle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._FireCircle.getTags (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._FireCircle - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._FireCircle.getEntitiesIterator (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike - **INHERITS** -> battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike.getStrikeSelector (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike.getAimingControlMode (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ThunderStrike._getErrorMsg (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._AfterburningItem__playSoundOnce (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem.getEntitiesIterator (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._AfterburningItem__cleanFullReadySound (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._cleanReadyStageSounds (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem.update (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._AfterburningItem__createAndPlaySound (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._playAlmostChargedSound (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._AfterburningItem__cleanAlmostReadySound (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem.getTags (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._soundUpdate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem.clear (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._playChargedSound (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem.canActivate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem.becomeReady (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._AfterburningItem._AfterburningItem__processReadyStateSounds (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._RepairPointItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._RepairPointItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._RepairPointItem.getTags (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._RepairPointItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._RepairPointItem.getEntitiesIterator (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeBomberItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeBomberItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ArcadeBomberItem.getAimingControlMode (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeBomberItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ArcadeBomberItem._getErrorMsg (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._GameplayConsumableItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._GameplayConsumableItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._GameplayConsumableItem.getTags (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._GameplayConsumableItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._GameplayConsumableItem.getEntitiesIterator (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ActivationError - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ActivationError - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ActivationError._make (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ActivationError - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.equipment_items._ActivationError.ctx (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items._ActivationError - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ActivationError._replace (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ActivationError - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ActivationError._asdict (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ActivationError - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.equipment_items._ActivationError.key (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot.getTags (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot.getEntitiesIterator (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot.update (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot.canActivate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShot.canDeactivate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.equipment_items.InCooldownError - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items - **IMPORTS** -> importlib (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayBomberItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayBomberItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplayBomberItem.getAimingControlMode (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayBomberItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplayBomberItem.getMarker (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeBomber - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeBomberItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeBomber - **INHERITS** -> battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._BRReplaySmoke - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplaySmokeItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._BRReplaySmoke - **INHERITS** -> battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items - **IMPORTS** -> AvatarInputHandler.MapCaseMode (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayArtilleryItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayArtilleryItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplayArtilleryItem.getMarker (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayArtilleryItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplayArtilleryItem.getMarkerColor (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._BRReplaySpawnBot - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._BRReplaySpawnBot - **INHERITS** -> battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner - **INHERITS** -> battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner.getStrikeSelector (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner.getAimingControlMode (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._BotSpawner._getErrorMsg (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeSmokeItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._SmokeItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeSmokeItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ArcadeSmokeItem.getAimingControlMode (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeSmokeItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ArcadeSmokeItem._getErrorMsg (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules._getEntitiesAreSafeKey (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules.getEntitiesIterator (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules.canActivate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._RepairCrewAndModules._getEntityUserString (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ShotPassion - **INHERITS** -> battle_royale.gui.battle_control.controllers.equipment_items._BuffItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ShotPassion - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ShotPassion.getTags (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ShotPassion - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ShotPassion.getEntitiesIterator (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeMineFieldItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeMineFieldItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ArcadeMineFieldItem.getAimingControlMode (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.activate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getEntitiesIterator (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getStage (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getPrevStage (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isInPreparing (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.setIndex (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isReady (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.showMarker (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getEquipmentID (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getTimeRemaining (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getMarker (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getEnemyMarkerColor (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getQuantity (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.index (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getDescriptor (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.alreadyReady (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.deactivate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isInCooldown (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getMarkerColor (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem._getMarkerConfigName (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getTotalTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isLocked (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isAvailableToUse (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.canActivate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getPrevQuantity (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getAnimationType (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.becomeReady (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getTags (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isReusable (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.showMinimapMarker (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isValid (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.setLocked (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.update (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isQuantityUsed (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.setQuantity (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getEnemyMarker (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.setServerPrevStage (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem._soundUpdate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.clear (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.wasPreparationCanceled (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.updateMapCase (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.isAvatar (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem._getMarkerConfig (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.getActivationCode (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem._getMarkerConfigTextColor (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.canDeactivate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.equipment_items._EquipmentItem.becomeAvailable (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items._RepairBattleRoyaleCrewAndModules - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._RepairBattleRoyaleCrewAndModules - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._RepairBattleRoyaleCrewAndModules._canActivate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._RepairBattleRoyaleCrewAndModules - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._RepairBattleRoyaleCrewAndModules._RepairBattleRoyaleCrewAndModules__hasDebuffComponentsForStop (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.ANIMATION_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._BRReplayBomber - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayBomberItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._BRReplayBomber - **INHERITS** -> battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem.getEntitiesIterator (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem.update (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem.getReplayTimeRemaining (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem.getCooldownPercents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplayItem.canActivate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._BRReplayCorrodingShot - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._BRReplayCorrodingShot - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._BRReplayCorrodingShot.update (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeSmoke - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeSmokeItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeSmoke - **INHERITS** -> battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._RegenerationKitBattleRoyaleItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._RegenerationKitBattleRoyaleItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._RegenerationKitBattleRoyaleItem.canActivate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._RegenerationKitBattleRoyaleItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._RegenerationKitBattleRoyaleItem.getActivationCode (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._RegenerationKitBattleRoyaleItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._RegenerationKitBattleRoyaleItem.getAnimationType (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.equipment_items._TriggerItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._TriggerItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._TriggerItem.getActivationCode (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector.getStrikeSelector (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._BRReplayMinefield - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._BRReplayMinefield - **INHERITS** -> battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo._make (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo._replace (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo.endTime (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo._asdict (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo - **DECLARES_PROPERTY** -> battle_royale.gui.battle_control.controllers.equipment_items.CorrodingShotInfo.stage (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.equipment_items._BRReplayThunderStrike - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._BRReplayThunderStrike - **INHERITS** -> battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShotIndicator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShotIndicator - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._CorrodingShotIndicator.updateIndicator (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AdaptationHealthRestore - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._AdaptationHealthRestore - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._AdaptationHealthRestore.getTags (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AdaptationHealthRestore - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._AdaptationHealthRestore.getEntitiesIterator (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._AdaptationHealthRestore - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._AdaptationHealthRestore.update (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplaySmokeItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ReplaySmokeItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ReplaySmokeItem.getMarker (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeMineFieldBattleRoyaleItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeMineFieldBattleRoyaleItem - **INHERITS** -> battle_royale.gui.battle_control.controllers.equipment_items._BomberStrikeSelector (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ArcadeMineFieldBattleRoyaleItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ArcadeMineFieldBattleRoyaleItem._getErrorMsg (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.equipment_items._ArtilleryItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._ArtilleryItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ArtilleryItem.getMarker (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._ArtilleryItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._ArtilleryItem.getMarkerColor (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.equipment_items._BuffItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.equipment_items._BuffItem - **DECLARES_METHOD** -> battle_royale.gui.battle_control.controllers.equipment_items._BuffItem.update (Runtime class dictionary)