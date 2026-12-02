# gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta
- **Objects:** 57
- **Updated:** 2026-12-02 11:02:51

## Objects

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/EpicBattleTrainingRoomMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "EpicBattleTrainingRoomMeta", 
    "TrainingRoomBase"
  ]
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.EpicBattleTrainingRoomMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onChangeTeamLane", 
    "onSwapTeamLane"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
  ]
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.EpicBattleTrainingRoomMeta.onChangeTeamLane

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accID, team, lane)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.EpicBattleTrainingRoomMeta"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.EpicBattleTrainingRoomMeta.onSwapTeamLane

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromTeam, fromLane, toTeam, toLane)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.EpicBattleTrainingRoomMeta"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 62, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_TrainingRoomBase__battleTypeIcon", 
    "_TrainingRoomBase__changeTrainingRoomSettings", 
    "_TrainingRoomBase__currentPlayerEntered", 
    "_TrainingRoomBase__doStartTraining", 
    "_TrainingRoomBase__getAdditionalInfo", 
    "_TrainingRoomBase__getCreatorFromRosters", 
    "_TrainingRoomBase__getErrorClientMessageData", 
    "_TrainingRoomBase__getMaxPlayersInTeam", 
    "_TrainingRoomBase__getPlayersMaxCount", 
    "_TrainingRoomBase__isActorAssigned", 
    "_TrainingRoomBase__me_onUserActionReceived", 
    "_TrainingRoomBase__showSettings", 
    "_TrainingRoomBase__swapTeamsInMinimap", 
    "_TrainingRoomBase__trainingArenaGuiType", 
    "_addListeners", 
    "_closeWindow", 
    "_closeWindows", 
    "_dispose", 
    "_doLeave", 
    "_handleSetPrebattleCoolDown", 
    "_isObserverModeEnabled", 
    "_makeAccountsData", 
    "_populate", 
    "_removeListeners", 
    "_showActionErrorMessage", 
    "_showRosters", 
    "_updateStartButton", 
    "_updateTrainingRoom", 
    "bwProto", 
    "canAssignToTeam", 
    "canChangePlayerTeam", 
    "canChangeSetting", 
    "canDestroyRoom", 
    "canSendInvite", 
    "canStartBattle", 
    "changeTeam", 
    "closeTrainingRoom", 
    "getPlayerTeam", 
    "itemsCache", 
    "lobbyContext", 
    "onEscape", 
    "onFocusIn", 
    "onPlayerStateChanged", 
    "onPlayerTeamNumberChanged", 
    "onRostersChanged", 
    "onSettingUpdated", 
    "onTeamStatesReceived", 
    "onTryClosing", 
    "onWindowMinimize", 
    "selectCommonVoiceChat", 
    "selectObserver", 
    "showPrebattleInvitationsForm", 
    "showTrainingSettings", 
    "startTraining", 
    "statsCollector", 
    "swapTeams", 
    "usersStorage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "gui.Scaleform.daapi.view.meta.TrainingRoomBaseMeta.TrainingRoomBaseMeta", 
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener"
  ]
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__battleTypeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__changeTrainingRoomSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__currentPlayerEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__doStartTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__getAdditionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__getCreatorFromRosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__getErrorClientMessageData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__getMaxPlayersInTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__getPlayersMaxCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__isActorAssigned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__me_onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, user, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__showSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__swapTeamsInMinimap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__trainingArenaGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._closeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, windowAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._closeWindows

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._handleSetPrebattleCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._isObserverModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._makeAccountsData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._showActionErrorMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._showRosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, rosters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._updateStartButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._updateTrainingRoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.canAssignToTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.canChangePlayerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.canChangeSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.canDestroyRoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.canSendInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.canStartBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.changeTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.closeTrainingRoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.getPlayerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onEscape

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onFocusIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, roster, accountInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onPlayerTeamNumberChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onRostersChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, rosters, full)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onSettingUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onTeamStatesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, team1State, team2State)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onWindowMinimize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.selectCommonVoiceChat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.selectObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.showPrebattleInvitationsForm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.showTrainingSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.startTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.swapTeams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase"
}

## Relationships

- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **INHERITS** -> gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **INHERITS** -> gui.Scaleform.daapi.view.meta.TrainingRoomBaseMeta.TrainingRoomBaseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.swapTeams (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__getPlayersMaxCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onEscape (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__currentPlayerEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._showActionErrorMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._removeListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onTeamStatesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._makeAccountsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__getAdditionalInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__trainingArenaGuiType (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.closeTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.canStartBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onRostersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__swapTeamsInMinimap (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__me_onUserActionReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.canSendInvite (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.changeTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._closeWindows (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._doLeave (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onWindowMinimize (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onSettingUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._isObserverModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__getCreatorFromRosters (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__battleTypeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.canChangeSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__getMaxPlayersInTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._addListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.startTraining (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.showTrainingSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.canChangePlayerTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.selectObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.selectCommonVoiceChat (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.getPlayerTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._updateStartButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onPlayerTeamNumberChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._handleSetPrebattleCoolDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._showRosters (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__doStartTraining (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__getErrorClientMessageData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.showPrebattleInvitationsForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.onFocusIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._updateTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.canDestroyRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__changeTrainingRoomSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__showSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase.canAssignToTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._closeWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.TrainingRoomBase._TrainingRoomBase__isActorAssigned (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.EpicBattleTrainingRoomMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.EpicBattleTrainingRoomMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.EpicBattleTrainingRoomMeta.onSwapTeamLane (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.EpicBattleTrainingRoomMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.EpicBattleTrainingRoomMeta.onChangeTeamLane (Runtime class dictionary)