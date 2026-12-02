# last_stand.gui.scaleform.daapi.view.battle.players_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.battle.players_panel
- **Objects:** 89
- **Updated:** 2026-12-02 11:21:22

## Objects

### last_stand.gui.scaleform.daapi.view.battle.players_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/players_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BattleReplay", 
    "BigWorld", 
    "CallbackDelayer", 
    "ICONS_SIZES", 
    "LSArenaPhasesComponent", 
    "LSPlayersPanel", 
    "LSPlayersPanelMeta", 
    "LSTeamInfoStatsComponent", 
    "LSVoipHelper", 
    "absolute_import", 
    "avatar_getter", 
    "buildBadge", 
    "g_playerEvents"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.ICONS_SIZES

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

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_onAvatarReady", 
    "_onBattleLoading", 
    "_setupEnvironment", 
    "cleanBCMarkers", 
    "getInstance", 
    "hideVehicleOnMinimap", 
    "isLastPhase", 
    "onCleanBCMarkersRequested", 
    "onDestroy", 
    "onHideVehicleOnMinimap", 
    "onPhaseChanged", 
    "onPhaseTimeChanged", 
    "set_activeEnvironment", 
    "set_activePhase", 
    "set_isBCMarkersCleanupEnabled", 
    "set_timeLeft"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent._onBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent._setupEnvironment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.cleanBCMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.getInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.hideVehicleOnMinimap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.isLastPhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.onCleanBCMarkersRequested

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.onHideVehicleOnMinimap

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.onPhaseChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.onPhaseTimeChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.set_activeEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.set_activePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.set_timeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_LSPlayersPanel__getVehicleMaxHealth", 
    "_LSPlayersPanel__onAvatarReady", 
    "_LSPlayersPanel__onPostMortemSwitched", 
    "_LSPlayersPanel__onRespawnBaseMoving", 
    "_LSPlayersPanel__setVehicleHealth", 
    "_LSPlayersPanel__updateAllTeamates", 
    "_LSPlayersPanel__updateTeamPanel", 
    "_LSPlayersPanel__updateTeamPanelImpl", 
    "_LSPlayersPanel__updateTeammate", 
    "_UPDATE_PERIOD", 
    "_dispose", 
    "_populate", 
    "arenaPhases", 
    "onTalkDown", 
    "onTalkUp", 
    "onVoiceChatClick", 
    "teamInfoStats"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__getVehicleMaxHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__onPostMortemSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noRespawnPossible, respawnAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__onRespawnBaseMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo, health, forceUpdate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__updateAllTeamates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__updateTeamPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__updateTeamPanelImpl

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__updateTeammate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo, hpCurrent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel.arenaPhases

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel.onTalkDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel.onTalkUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel.onVoiceChatClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel.teamInfoStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "as_setIsTalkS", 
    "as_setPlayerDeadS", 
    "as_setPlayerPanelHpS", 
    "as_setPlayerPanelInfoS", 
    "as_setPostmortemS", 
    "as_setVoiceChatActivatedS", 
    "as_setVoiceChatAvailableS", 
    "as_setVoiceChatBindingsS", 
    "as_setVoiceChatEnabledS", 
    "onTalkDown", 
    "onTalkUp", 
    "onVoiceChatClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setIsTalkS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTalk)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setPlayerDeadS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setPlayerPanelHpS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID, hpMax, hpCurrent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setPlayerPanelInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setPostmortemS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPostmortem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setVoiceChatActivatedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActivated)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setVoiceChatAvailableS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setVoiceChatBindingsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatBind, talkBind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setVoiceChatEnabledS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.onTalkDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.onTalkUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.onVoiceChatClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_getValue", 
    "getAssist", 
    "getBlocked", 
    "getDamage", 
    "getInstance", 
    "getTeamHealth", 
    "getTeamSouls", 
    "onDestroy", 
    "set_assist", 
    "set_blocked", 
    "set_damage", 
    "set_teamHealth"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.getAssist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.getBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.getDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.getInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.getTeamHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.getTeamSouls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.set_assist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.set_blocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.set_damage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.set_teamHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_LSVoipHelper__component", 
    "_LSVoipHelper__getKeyBind", 
    "_LSVoipHelper__handleKeyDown", 
    "_LSVoipHelper__handleKeyUp", 
    "_LSVoipHelper__handleVoipStatusKeyEvent", 
    "_LSVoipHelper__isAvailable", 
    "_LSVoipHelper__sessionProvider", 
    "_LSVoipHelper__settingsCore", 
    "_LSVoipHelper__subscribe", 
    "_LSVoipHelper__unsubscribe", 
    "_LSVoipHelper__update", 
    "_onSettingsChanged", 
    "_playsound", 
    "_updateMapping", 
    "_voipController", 
    "dispose", 
    "isEnabled", 
    "isJoined", 
    "populate", 
    "toggleChannelConnection", 
    "toggleMute"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._LSVoipHelper__getKeyBind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._LSVoipHelper__handleKeyDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._LSVoipHelper__handleKeyUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._LSVoipHelper__handleVoipStatusKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._LSVoipHelper__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._LSVoipHelper__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._LSVoipHelper__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._playsound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._updateMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._voipController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper.isJoined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper.populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper.toggleChannelConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper.toggleMute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isMuted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.buildBadge

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.battle.players_panel.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta - **INHERITS** -> gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setPlayerPanelInfoS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setIsTalkS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setVoiceChatBindingsS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setVoiceChatAvailableS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.onVoiceChatClick (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setPostmortemS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setVoiceChatActivatedS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.onTalkDown (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setPlayerDeadS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setPlayerPanelHpS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.onTalkUp (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanelMeta.as_setVoiceChatEnabledS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.getAssist (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.getTeamHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.getInstance (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.set_teamHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.set_blocked (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.set_damage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.getBlocked (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent._getValue (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.getDamage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.set_assist (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSTeamInfoStatsComponent.getTeamSouls (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer.delayCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer.destroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.CallbackDelayer.stopCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._LSVoipHelper__handleKeyUp (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._playsound (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper.populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._onSettingsChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._LSVoipHelper__subscribe (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._LSVoipHelper__handleVoipStatusKeyEvent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._LSVoipHelper__handleKeyDown (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper.isJoined (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._updateMapping (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._voipController (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper.isEnabled (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper.dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._LSVoipHelper__update (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._LSVoipHelper__unsubscribe (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper.toggleChannelConnection (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper.toggleMute (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSVoipHelper._LSVoipHelper__getKeyBind (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.ICONS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.players_panel - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.cleanBCMarkers (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.onPhaseTimeChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.set_activeEnvironment (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.onCleanBCMarkersRequested (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.onHideVehicleOnMinimap (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent._onAvatarReady (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.onPhaseChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent._setupEnvironment (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.set_activePhase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.getInstance (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent._onBattleLoading (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.set_timeLeft (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.hideVehicleOnMinimap (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSArenaPhasesComponent.isLastPhase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel - **INHERITS** -> last_stand.gui.scaleform.daapi.view.meta.LSPlayersPanelMeta.LSPlayersPanelMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__onAvatarReady (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__updateTeamPanelImpl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel.teamInfoStats (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel.onTalkDown (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel.onTalkUp (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel.arenaPhases (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__updateTeamPanel (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel.onVoiceChatClick (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__onPostMortemSwitched (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__updateAllTeamates (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__onRespawnBaseMoving (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__getVehicleMaxHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__setVehicleHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.players_panel.LSPlayersPanel._LSPlayersPanel__updateTeammate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.players_panel - **IMPORTS** -> BigWorld (Runtime module namespace reference)