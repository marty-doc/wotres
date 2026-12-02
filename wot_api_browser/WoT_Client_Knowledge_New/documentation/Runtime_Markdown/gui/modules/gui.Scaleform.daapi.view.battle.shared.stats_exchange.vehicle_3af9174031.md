# gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle
- **Objects:** 75
- **Updated:** 2026-12-02 11:00:53

## Objects

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/vehicle.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "AllySortedIDsComposer", 
    "BiSortedIDsComposer", 
    "EnemySortedIDsComposer", 
    "IBattleSessionProvider", 
    "ICONS_SIZES", 
    "ISortedIDsComposer", 
    "MAX_GRADE_ID", 
    "PrestigeConstants", 
    "TeamsCorrelationIDsComposer", 
    "TeamsSortedIDsComposer", 
    "TotalStatsComposer", 
    "VehicleInfoComponent", 
    "VehicleStatsComponent", 
    "VehicleStatusComponent", 
    "VehiclesExchangeBlock", 
    "VehiclesSortedIDsComposer", 
    "absolute_import", 
    "broker", 
    "buildBadge", 
    "dependency", 
    "vos_collections"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.AllySortedIDsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "addSortIDs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.AllySortedIDsComposer.addSortIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnemy, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.AllySortedIDsComposer"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "addSortIDs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.BiDirectionComposer", 
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer.addSortIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnemy, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.EnemySortedIDsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "addSortIDs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.EnemySortedIDsComposer.addSortIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnemy, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.EnemySortedIDsComposer"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ICONS_SIZES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "X110", 
    "X220", 
    "X232", 
    "X24", 
    "X32", 
    "X320", 
    "X48", 
    "X550", 
    "X80"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "addSortIDs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer.addSortIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnemy, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.MAX_GRADE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

21

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.PrestigeConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "GRADES_NUMBER", 
    "GRADE_MIN_LEVEL", 
    "MAX_GRADE_MARK_ID", 
    "PRESTIGE_MAX_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TeamsCorrelationIDsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TeamsSortedIDsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_stats", 
    "addTotalStats", 
    "clear", 
    "compose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComposer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer.addTotalStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer.compose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_VehicleInfoComponent__sessionProvider", 
    "_data", 
    "addVehicleInfo", 
    "clear", 
    "get"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfoVO, overrides)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "addStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.VehicleComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent.addStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vStatsVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_dogTag", 
    "_idsComposers", 
    "_statsComposers", 
    "_status", 
    "_vehicleID", 
    "addSortIDs", 
    "addTotalStats", 
    "addVehicleInfo", 
    "clear", 
    "get"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.addSortIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.addTotalStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfoVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_idsComposers", 
    "_statsComposers", 
    "addSortIDs", 
    "addTotalStats", 
    "clear", 
    "get"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock.addSortIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP, *flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock.addTotalStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "addSortIDs", 
    "removeObserverIDs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.SingleSideComposer", 
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer.addSortIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnemy, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer.removeObserverIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer"
}

### gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.buildBadge

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.BiDirectionComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer.addSortIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.PrestigeConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.AllySortedIDsComposer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.AllySortedIDsComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.AllySortedIDsComposer.addSortIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeBlock (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock.addTotalStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesExchangeBlock.addSortIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TeamsCorrelationIDsComposer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.VehicleComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent.addStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer.addSortIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle - **IMPORTS** -> gui.battle_control.arena_info.vos_collections (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TeamsSortedIDsComposer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.BiSortedIDsComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.SingleSideComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ISortedIDsComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer.removeObserverIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer.addSortIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.IExchangeComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer.compose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer.addTotalStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TotalStatsComposer.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.ICONS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.addTotalStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.addSortIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatusComponent.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.ExchangeComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.EnemySortedIDsComposer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehiclesSortedIDsComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.EnemySortedIDsComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.EnemySortedIDsComposer.addSortIDs (Runtime class dictionary)