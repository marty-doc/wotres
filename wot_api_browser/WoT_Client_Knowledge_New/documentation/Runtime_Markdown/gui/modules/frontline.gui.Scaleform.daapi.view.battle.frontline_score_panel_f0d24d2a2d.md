# frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel
- **Objects:** 73
- **Updated:** 2026-12-02 10:59:04

## Objects

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_score_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BigWorld", 
    "EPIC_CONSTS", 
    "FrontlineScorePanel", 
    "FrontlineScorePanelMeta", 
    "IBattleSessionProvider", 
    "LOG_ERROR", 
    "PlayerMission", 
    "absolute_import", 
    "dependency", 
    "division", 
    "viewitems"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.ARENA_PERIOD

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.EPIC_CONSTS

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_FrontlineScorePanel__onArenaPeriodChange", 
    "_FrontlineScorePanel__onDestructibleEntityAdded", 
    "_FrontlineScorePanel__onDestructibleEntityHealthChanged", 
    "_FrontlineScorePanel__onHQBattleStarted", 
    "_FrontlineScorePanel__onHQDestroyed", 
    "_FrontlineScorePanel__onNearestObjectiveChanged", 
    "_FrontlineScorePanel__onPlayerMissionReset", 
    "_FrontlineScorePanel__onPlayerMissionUpdated", 
    "_FrontlineScorePanel__onRespawnVisibilityChanged", 
    "_FrontlineScorePanel__onSectorBaseAdded", 
    "_FrontlineScorePanel__onSectorBaseCaptured", 
    "_FrontlineScorePanel__onSectorBasePointsUpdate", 
    "_FrontlineScorePanel__onSpectatorModeChanged", 
    "_FrontlineScorePanel__onVehicleDeployed", 
    "_FrontlineScorePanel__removeTarget", 
    "_FrontlineScorePanel__updateTarget", 
    "_dispose", 
    "_populate", 
    "sessionProvider"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.meta.FrontlineScorePanelMeta.FrontlineScorePanelMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onArenaPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaPeriod, endTime, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onDestructibleEntityAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onDestructibleEntityHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hqID, newHealth, maxHealth, attackerID, attackReason, hitFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onHQBattleStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onHQDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onNearestObjectiveChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objID, objDistance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onPlayerMissionReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onPlayerMissionUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onRespawnVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onSectorBaseAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorBase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onSectorBaseCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id_, isPlayerTeam)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onSectorBasePointsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id_, isPlayerTeam, points, capturingStopped, invadersCount, expectedCaptureTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onSpectatorModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onVehicleDeployed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__removeTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__updateTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "as_headquarterDestroyedS", 
    "as_setPrebattleTimerS", 
    "as_setTargetS", 
    "as_updateBasesS", 
    "as_updateHeadquarterHealthS", 
    "as_updatePointsForBaseS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta.as_headquarterDestroyedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta.as_setPrebattleTimerS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, remainingPrebattleTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta.as_setTargetS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetType, targetId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta.as_updateBasesS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, west, center, east)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta.as_updateHeadquarterHealthS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id, healthInPercent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta.as_updatePointsForBaseS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "PlayerMissionData", 
    "generateData", 
    "isBaseMission", 
    "isEmptyMission", 
    "isObjectivesMission"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission.PlayerMissionData

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

PlayerMissionData(objectiveType, objectiveID, missionText, subText)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission.generateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission.isBaseMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission.isEmptyMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission.isObjectivesMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel - **INHERITS** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineScorePanelMeta.FrontlineScorePanelMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onSpectatorModeChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onNearestObjectiveChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onPlayerMissionReset (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onSectorBaseAdded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onDestructibleEntityAdded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onHQDestroyed (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onPlayerMissionUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onVehicleDeployed (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__updateTarget (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onArenaPeriodChange (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__removeTarget (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onHQBattleStarted (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onRespawnVisibilityChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onSectorBaseCaptured (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onDestructibleEntityHealthChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onSectorBasePointsUpdate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.EPIC_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission.isObjectivesMission (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission.PlayerMissionData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission.isBaseMission (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission.isEmptyMission (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission.generateData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta.as_setTargetS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta.as_updateBasesS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta.as_updateHeadquarterHealthS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta.as_setPrebattleTimerS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta.as_headquarterDestroyedS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta.as_updatePointsForBaseS (Runtime class dictionary)