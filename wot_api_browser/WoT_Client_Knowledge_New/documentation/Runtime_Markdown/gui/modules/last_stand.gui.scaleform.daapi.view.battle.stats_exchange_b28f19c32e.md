# last_stand.gui.scaleform.daapi.view.battle.stats_exchange

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.battle.stats_exchange
- **Objects:** 67
- **Updated:** 2026-12-02 11:21:25

## Objects

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/stats_exchange.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "DynamicVehicleStatsComponent", 
    "IBattleSessionProvider", 
    "LSBattleStatisticDataControllerMeta", 
    "LSBiDirectionComposer", 
    "LSEnemySingleSideComposer", 
    "LSEnemySortedIDsComposer", 
    "LSKeys", 
    "LSSortKey", 
    "LSStatisticsDataController", 
    "LSTeamsCorrelationIDsComposer", 
    "LSTeamsSortedIDsComposer", 
    "LSVehicleInfoComponent", 
    "VEHICLE_BATTLE_TYPES_ORDER_INDICES", 
    "VehicleInfoSortKey", 
    "absolute_import", 
    "broker", 
    "cmp", 
    "createExchangeBroker", 
    "dependency", 
    "toUpper", 
    "vehicle"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.DynamicVehicleStatsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_chatCommand", 
    "_chatCommandFlags", 
    "_frags", 
    "_spottedStatus", 
    "addStats", 
    "clear", 
    "get", 
    "settingsCore"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.DynamicVehicleStatsComponent.addStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vStatsVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.DynamicVehicleStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.DynamicVehicleStatsComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.DynamicVehicleStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.DynamicVehicleStatsComponent.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.DynamicVehicleStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider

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

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSBattleStatisticDataControllerMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ClassicStatisticsDataController"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSBiDirectionComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.BiDirectionComposer"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySingleSideComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "addItem", 
    "compose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.SingleSideComposer"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySingleSideComposer.addItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySingleSideComposer"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySingleSideComposer.compose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySingleSideComposer"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySortedIDsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "addSortIDs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.EnemySortedIDsComposer"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySortedIDsComposer.addSortIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnemy, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySortedIDsComposer"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "VOIP_CONNECTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSKeys"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSKeys.getKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (static=True)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSKeys"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSKeys.getSortingKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (static=True)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSKeys"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSSortKey"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSStatisticsDataController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_createExchangeBroker"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta.LSBattleStatisticDataControllerMeta"
  ]
}

**Additional Topics:** Statistics and Analytics

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSStatisticsDataController._createExchangeBroker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, exchangeCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSTeamsCorrelationIDsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TeamsCorrelationIDsComposer"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSTeamsSortedIDsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TeamsSortedIDsComposer"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSVehicleInfoComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_LSVehicleInfoComponent__getVoiceChatConnected", 
    "_LSVehicleInfoComponent__sessionProvider", 
    "addVehicleInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSVehicleInfoComponent._LSVehicleInfoComponent__getVoiceChatConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vInfoVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSVehicleInfoComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSVehicleInfoComponent.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfoVO, overrides)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSVehicleInfoComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.VehicleInfoSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_cmp", 
    "vInfoVO", 
    "vStatsVO"
  ], 
  "bases": [
    "gui.shared.sort_key.SortKey"
  ]
}

**Additional Topics:** Vehicles

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.VehicleInfoSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.stats_exchange.VehicleInfoSortKey"
}

**Additional Topics:** Vehicles

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.cmp

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.createExchangeBroker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (exchangeCtx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.battle.stats_exchange.toUpper

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (string)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSBattleStatisticDataControllerMeta - **INHERITS** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.ClassicStatisticsDataController (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySortedIDsComposer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.EnemySortedIDsComposer (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySortedIDsComposer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySortedIDsComposer.addSortIDs (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.BATTLE_CTRL_ID - **INHERITS** -> gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.BATTLE_CTRL_ID - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSTeamsSortedIDsComposer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TeamsSortedIDsComposer (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySingleSideComposer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.SingleSideComposer (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySingleSideComposer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySingleSideComposer.compose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySingleSideComposer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSEnemySingleSideComposer.addItem (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSSortKey - **INHERITS** -> gui.battle_control.arena_info.vos_collections.VehicleInfoSortKey (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSSortKey - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSSortKey._cmp (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.DynamicVehicleStatsComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.DynamicVehicleStatsComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.DynamicVehicleStatsComponent.get (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.DynamicVehicleStatsComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.DynamicVehicleStatsComponent.clear (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.DynamicVehicleStatsComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.DynamicVehicleStatsComponent.addStats (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSKeys - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSKeys._member_type_ (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSKeys - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSKeys.getSortingKeys (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSKeys - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSKeys.getKeys (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSBiDirectionComposer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker.BiDirectionComposer (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSVehicleInfoComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleInfoComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSVehicleInfoComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSVehicleInfoComponent._LSVehicleInfoComponent__getVoiceChatConnected (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSVehicleInfoComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSVehicleInfoComponent.addVehicleInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.VehicleInfoSortKey - **INHERITS** -> gui.shared.sort_key.SortKey (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.VehicleInfoSortKey - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.VehicleInfoSortKey._cmp (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSStatisticsDataController - **INHERITS** -> last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta.LSBattleStatisticDataControllerMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSStatisticsDataController - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSStatisticsDataController._createExchangeBroker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.stats_exchange.LSTeamsCorrelationIDsComposer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.TeamsCorrelationIDsComposer (Runtime class __bases__)